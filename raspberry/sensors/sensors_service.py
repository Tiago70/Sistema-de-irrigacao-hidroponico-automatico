from .sensors import (
    Conductivity,
    Clock,
    Temperature,
    WaterPump
)
from arduino_serial.service import SerialService
from datetime import datetime
from events.event_bus import EventBus
from schemas.events import WarningNotification, DataNotification

class ConductivityService:
    def __init__(self, serial: SerialService, event_bus: EventBus, conductivity: Conductivity) -> None:
        self._serial = serial
        self._event_bus = event_bus
        self._conductivity = conductivity
        self.name = 'conductivity'

    async def get(self) -> float:
        return float(
            await self._serial.execute(
                self._conductivity.code,
                self._conductivity.get_read_command()
            )
        )
    
    async def measure(self) -> None:
        value = await self.get()

        if self._conductivity.is_high(value):
            description = (
                "The conductivity sensor reading is above the limit.\n"
                f"Measured value: {value}.\n"
                f"Maximum value: {self._conductivity.max}"
            )
            await self._event_bus.publish(
                WarningNotification(
                    description=description,
                    sensor_name=self.name,
                    value=value
                )
            )

        if self._conductivity.is_low(value):
            description = (
                "The conductivity sensor reading is below the limit.\n"
                f"Measured value: {value}.\n"
                f"Minimum value: {self._conductivity.min}"
            )
            await self._event_bus.publish(
                WarningNotification(
                    description=description,
                    sensor_name=self.name,
                    value=value
                )
            )

        await self._event_bus.publish(
            DataNotification(
                current_value=value,
                sensor_name=self.name
            )
        )

    def update_range(self, min: float | None = None, max: float | None = None) -> None:        
        self._conductivity.update_range(min, max)
        
class ClockService:
    def __init__(self, serial: SerialService, clock: Clock) -> None:
        self._serial = serial
        self._clock = clock
        self.name = 'clock'

    async def get(self) -> datetime:
        value = await self._serial.execute(self._clock.code, self._clock.get_read_command())
        return datetime.fromisoformat(value)

class TemperatureService:
    def __init__(self, serial: SerialService, event_bus: EventBus, temperature: Temperature) -> None:
        self._serial = serial
        self._event_bus = event_bus
        self._temperature = temperature
        self.name = 'temperature'

    async def get(self) -> float:
        return float(
            await self._serial.execute(
                self._temperature.code,
                self._temperature.get_read_command()
            )
        )
    
    async def measure(self) -> None:
        value = await self.get()

        if self._temperature.is_high(value):
            description = (
                "The temperature sensor reading is above the limit.\n"
                f"Measured value: {value}.\n"
                f"Maximum value: {self._temperature.max}"
            )
            await self._event_bus.publish(
                WarningNotification(
                    description=description,
                    sensor_name=self.name,
                    value=value
                )
            )

        if self._temperature.is_low(value):
            description = (
                "The temperature sensor reading is below the limit.\n"
                f"Measured value: {value}.\n"
                f"Minimum value: {self._temperature.min}"
            )
            await self._event_bus.publish(
                WarningNotification(
                    description=description,
                    sensor_name=self.name,
                    value=value
                )
            )

        await self._event_bus.publish(
            DataNotification(
                current_value=value,
                sensor_name=self.name
            )
        )

    def update_range(self, min: float | None = None, max: float | None = None) -> None:
        self._temperature.update_range(min, max)

class WaterPumpService:
    def __init__(self, serial: SerialService, event_bus: EventBus, water_pump: WaterPump) -> None:
        self._serial = serial
        self._event_bus = event_bus
        self._water_pump = water_pump
        self.name = 'water_pump'

    async def get(self) -> bool:
        return bool(
            await self._serial.execute(
                self._water_pump.code,
                self._water_pump.get_read_command()
            )
        )
    
    async def turn_on(self) -> None:
        value = bool(
            await self._serial.execute(
                self._water_pump.code,
                self._water_pump.get_turn_on_command()
            )
        )

        await self._event_bus.publish(
            DataNotification(
                current_value=value,
                sensor_name=self.name
            )
        )

    async def turn_off(self) -> None:
        value = bool(
            await self._serial.execute(
                self._water_pump.code,
                self._water_pump.get_turn_off_command()
            )
        )

        await self._event_bus.publish(
            DataNotification(
                current_value=value,
                sensor_name=self.name
            )
        )