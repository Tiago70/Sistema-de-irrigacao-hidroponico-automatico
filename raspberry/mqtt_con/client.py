"""
Código responsável por manter a conexão MQTT, 
escutar por mensagens e enviar notificações.
"""

import ssl
import asyncio

from aiomqtt import Client
from .controller.registry import MqttRouter
from schemas.events import Notification

class ClientRasp:
    def __init__(
        self,
        hostname: str,
        port: int,
        username: str,
        password: str,
        rasp_id: str,
        dispatcher: MqttRouter,
        notification_topic: str = 'notifications',
        response_topic: str = 'responses',
    ) -> None:
        self.client = Client(
            hostname=hostname,
            port=port, 
            username=username, 
            password=password,
            tls_context=ssl.create_default_context(),
            keepalive=30
        )
        self._active_client: Client | None = None
        self._rasp_id = rasp_id
        self._dispatcher = dispatcher
        self._notification_topic = notification_topic
        self._response_topic = response_topic

    async def _execute(self, topic: str, payload: str):
        route = topic.removeprefix(f"{self._rasp_id}/")
        return await self._dispatcher.dispatch(route, payload)
    
    async def _listen(self, client: Client):
        await client.subscribe(f"{self._rasp_id}/#")
        async for message in client.messages:
            response = await self._execute(
                message.topic.value, message.payload.decode('utf-8')
            )

            await client.publish(
                f"{self._response_topic}/{self._rasp_id}/{response.type}",
                payload=response.model_dump_json(exclude_none=True)
            )

    async def connect(self):
         while True:
            try:
                async with self.client as client:
                    self._active_client = client

                    # possível indicador de sucesso via led aqui
                    print("Conectado ao broker MQTT")
                    await self._listen(client)
                    
            except Exception as e:
                # possível indicador de desconexão via led
                print("Erro de conexão, tentando novamente em 5 segundos...")
                print(e)
                await asyncio.sleep(5)

                # se necessario, colocar mais verificações de erro aqui
            finally:
                self._active_client = None

    async def notify(self, notf: Notification):
        if self._active_client is None:
            # caso precise, crie uma fila para armazenar notificações
            # enquanto estiver desconectado
            return

        # LEMBRETE: caso o cliente perca a conexão com o broker mqtt,
        # levará cerca de 30 segundos para detectar a desconexão, por
        # isso, o _active_client irá ficar desatualizado nesse intervalo
        # de tempo. Para não acontecer erros soltos ao tentar publicar,
        # deve-se colocar um tratemento de erro adequado aqui
        await self._active_client.publish(
            f"{self._notification_topic}/{self._rasp_id}/{notf.type}",
            payload=notf.model_dump_json(exclude_none=True)
        )
