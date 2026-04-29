"""
Codigo responsável por controlar o relógio RTC que está no arduino
"""

from schemas.serial_response import SerialResponse as Response
from arduino_serial.service import SerialService
from events.event_bus import EventBus
from .sensor import Sensor

class Clock(Sensor):
    def __init__(
            self,
            serial_service: SerialService,
            bus: EventBus
        ) -> None:
        super().__init__(serial_service, bus)
        self.sensor_code = 'R'
        self.commands = {
            'read': '',
        }

    async def read(self) -> Response:
        result = await self.serial.execute(self.sensor_code, self.commands['read'])
    
        if not result.success and result.error:
            await self.on_error(
                f'An error occurred while reading the clock: \
                    {result.error.message}, type: {result.error.error_type}'
            )

        return result