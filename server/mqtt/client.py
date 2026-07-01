import asyncio
import ssl
from typing import Awaitable, Callable
from aiomqtt import Client
from schemas.errors.mqtt import MQTTException

class MQTTClient:
    """ Representa conexão com o servidor mqtt """
    def __init__(
        self,
        broker: str,
        port: int,
        username: str,
        password: str,
    ):
        self._broker = broker
        self._port = port
        self._username = username
        self._password = password

        self._connection: Client | None = None
        self._on_message: Callable[[str, str], Awaitable[None]] | None = None

    def set_on_message(self, on_message: Callable[[str, str], Awaitable[None]]):
        """
        Define uma função para ser chamada sempre que
        chegar uma nova mensagem do cliente mqtt
        """
        self._on_message = on_message

    async def _listen(self, client: Client):
        """ Espera por novas mensagens para sempre """
        await client.subscribe("responses/#")
        await client.subscribe("notifications/#")

        async for message in client.messages:
            if not self._on_message:
                continue

            try:
                await self._on_message(message.topic.value, message.payload.decode("utf-8"))
            except Exception as e:
                # aqui não deve passar nenhum erro, caso contrário
                # irá desconectar o cliente do broker mqtt
                print('erro chegou até o cliente mqtt:', e)

    async def publish(self, topic: str, data: str):
        """ Publica uma mensagem no tópico informado """
        if not self._connection:
            print("Nenhum cliente conectado para enviar a mensagem")
            raise MQTTException("MQTT client not conncected")
        await self._connection.publish(topic, data)

    async def connect(self):
        """ Conecta o cliente ao broker """
        client = Client(
            self._broker,
            self._port,
            username=self._username,
            password=self._password,
            tls_context=ssl.create_default_context(),
        )
        
        while True:
            try:
                async with client as conn:
                    print("Cliente mqtt conectado")
                    self._connection = conn
                    await self._listen(conn)
            
            except asyncio.CancelledError:
                print("Cliente mqtt finalizado")
                break

            # colocar um erro especifico depois
            except Exception as e:
                # log de erro de conexao aqui
                print("Desconectado do broker\n\n", e)

            finally:
                self._connection = None
                await asyncio.sleep(5)
