"""
Código resposável por entregar mensagens entre os módulos
do sistema
"""

from typing import Callable, Awaitable, Type, TypeVar
from schemas.events import Event

E = TypeVar('E', bound=Event)

class EventBus:
    def __init__(self):
        self._subscribers: dict[Type[Event], list[Callable[[Event], Awaitable[None]]]] = {}

    def subscribe(self, event: Type[E], handler: Callable[[E], Awaitable[None]]):
        if event not in self._subscribers: 
            self._subscribers[event] = []
            
        self._subscribers[event].append(handler)    # type: ignore

    async def publish(self, event: Event):
        for event_type, handlers in self._subscribers.items():
            if isinstance(event, event_type):
                for handler in handlers:
                    await handler(event)
