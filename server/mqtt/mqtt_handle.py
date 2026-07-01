import json
from typing import Type, TypeVar, Callable, Awaitable

from schemas.errors.mqtt import MQTTValidationException
from .schemas import (
    MQTTMessage,
    MQTTResponse,
    NotificationMessage,
    to_response,
    to_notification
)

E = TypeVar('E', bound=MQTTMessage)

class MQTTHandle:
    def __init__(self) -> None:
        self._handlers: dict[Type[MQTTMessage], list[Callable[[MQTTMessage], Awaitable[None]]]] = {}

    def register(self, event: Type[E], handle: Callable[[E], Awaitable[None]]):
        if event not in self._handlers:
            self._handlers[event] = []

        self._handlers[event].append(handle)    # type: ignore

    def _parse_response(self, payload: str) -> MQTTResponse:
        obj = json.loads(payload)
        return to_response(obj)
    
    def _parse_notification(self, device:str , payload: str) -> NotificationMessage:
        obj = json.loads(payload)
        obj['device_id'] = device
        return to_notification(obj)

    async def _execute_handlers(self, message: MQTTMessage):
        for event, handlers in self._handlers.items():
            if not isinstance(message, event):
                continue

            for handle in handlers:
                try:
                    await handle(message)
                except Exception as e:
                    print('Erro ao executar handler: ', e)
        
    async def _on_message(self, topic: str, payload: str):
        try:
            if topic.startswith("notifications"):
                # poivel melhoria aqui
                device = topic.split("/")[1]  # Extrai o ID do dispositivo do tópico
                message = self._parse_notification(device, payload)
            else:
                message = self._parse_response(payload)
        except json.JSONDecodeError as e:
            print("Falha de comunicação mqtt: corpo json inválido", e)
        except MQTTValidationException as e:
            # log de comunicação aqui
            print(f"Falha de comunicação mqtt: não foi possível validar o tipo da resposta", e)
        else:
            await self._execute_handlers(message)