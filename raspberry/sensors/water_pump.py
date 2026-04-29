"""
Codigo responsável por controlar a bomba de água
"""

from schemas.serial_response import SerialResponse as Response
from arduino_serial.service import SerialService
from events.event_bus import EventBus
from .sensor import Sensor

class WaterPump(Sensor):
    def __init__(
            self,
            serial_service: SerialService,
            bus: EventBus
        ) -> None:
        super().__init__(serial_service, bus)
        self.sensor_code = 'B'
        self.commands = {
            'read': '',
            'on': '1',
            'off': '0'
        }

    async def read(self) -> Response:
        result = await self.serial.execute(self.sensor_code, self.commands['read'])
        if not result.success and result.error:
            await self.on_error(
                f'An error occurred while reading the water pump: {result.error.message}, \
                    type: {result.error.error_type}'
                )
        return result

    async def turn_on(self) -> None:
        result = await self.serial.execute(self.sensor_code, self.commands['on'])
        if not result.success and result.error:
            await self.on_error(
                f'An error occurred while turning on the water pump: {result.error.message}, \
                    type: {result.error.error_type}'
                )

    async def turn_off(self) -> None:
        result = await self.serial.execute(self.sensor_code, self.commands['off'])
        if not result.success and result.error:
            await self.on_error(
                f'An error occurred while turning off the water pump: {result.error.message}, \
                    type: {result.error.error_type}'
                )