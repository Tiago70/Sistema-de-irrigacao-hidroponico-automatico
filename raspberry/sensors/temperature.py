"""
Codigo responsável por controlar o sensor de temperatura
"""

from schemas.serial_response import SerialResponse as Response
from arduino_serial.service import SerialService
from events.event_bus import EventBus
from .sensor import Sensor

class Temperature(Sensor):
    def __init__(
            self,
            min_value: float,
            max_value: float,
            serial_service: SerialService,
            bus: EventBus
        ) -> None:
        super().__init__(serial_service, bus)
        self.min = min_value
        self.max = max_value

        self.sensor_code = 'T'
        self.commands = {
            'read': '',
        }

    async def read(self) -> Response:
        return await self.serial.execute(self.sensor_code, self.commands['read'])
    
    def is_out_of_range(self, value: float) -> bool:
        return value < self.min or value > self.max

    async def measure(self) -> None:
        result = await self.read()

        if not result.success and result.error:
            await self.on_error(
                f'An error occurred while reading the temperature: \
                    {result.error.message}, type: {result.error.error_type}'
            )
            return

        if result.payload is None:
            await self.on_error(
                'An error occurred while reading the temperature: No payload received'
            )
            return
        
        value = float(result.payload)
        if self.is_out_of_range(value):
            await self.on_warning(
                f'Temperature is out of range: {value}°C'
            )

        await self.on_meansure(f'{value}')

    def edit_range(self, min_value: float | None = None, max_value: float | None = None):
        if min_value is not None:
            self.min = min_value

        if max_value is not None:
            self.max = max_value