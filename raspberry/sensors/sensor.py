"""
Classe base para os sensores
"""

from events.event_bus import EventBus
from arduino_serial.service import SerialService
from events.events_types import NotificationCreated
from schemas.notification import Notification, NotificationType

class Sensor:
    def __init__(self, serial_service: SerialService, bus: EventBus):
        self.serial = serial_service
        self.bus = bus

    async def on_error(self, message: str) -> None:
        notf = Notification(NotificationType.ERROR, message)
        await self.bus.publish(NotificationCreated(notf))

    async def on_warning(self, message: str) -> None:
        notf = Notification(NotificationType.WARNING, message)
        await self.bus.publish(NotificationCreated(notf))

    async def on_meansure(self, message: str) -> None:
        notf = Notification(NotificationType.DATA, message)
        await self.bus.publish(NotificationCreated(notf))