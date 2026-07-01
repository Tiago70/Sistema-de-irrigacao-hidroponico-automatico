"""
Encapsulamento da lógica de criação dos objetos e dependecias
"""

from config import SystemConfManager
from arduino_serial import SerialService, IoSerial, SerialConnection
from events import EventBus
from scheduler import Scheduler
from sensors import (
    Temperature,
    Conductivity,
    WaterPump,
    Clock,
    TemperatureService,
    ConductivityService,
    ClockService,
    WaterPumpService
)

from mqtt_con import ClientRasp, MqttRouter, mqtt_routes

def mount_config_manager() -> SystemConfManager:
    return SystemConfManager()

def mount_serial(manager: SystemConfManager) -> SerialService:
    sys_conf = manager.get_system_conf()
    serial_conf = sys_conf.serial

    serial_con = SerialConnection(
        serial_conf.port, 
        serial_conf.baudrate, 
        serial_conf.timeout
    )

    io_serial = IoSerial(serial_con.connect())
    return SerialService(io_serial)

def mount_event_bus() -> EventBus:
    return EventBus()

def mount_scheduler(event_bus: EventBus) -> Scheduler:
    return Scheduler(event_bus)

def mount_temp_sensor(
        manager: SystemConfManager,
    ) -> Temperature:
    sys_conf = manager.get_sensor_conf()
    temp = sys_conf.sensors.temperature

    return Temperature(temp.range.min, temp.range.max)

def mount_condut_sensor(
        manager: SystemConfManager,
    ) -> Conductivity:
    sys_conf = manager.get_sensor_conf()
    cond = sys_conf.sensors.conductivity

    return Conductivity(cond.range.min, cond.range.max)

def mount_water_pump(
    ) -> WaterPump:
    return WaterPump()

def mount_clock(
    ) -> Clock:
    return Clock()

def mount_temp_sensor_service(serial: SerialService, event_bus: EventBus, temperature: Temperature):
    return TemperatureService(serial, event_bus, temperature)

def mount_condut_sensor_service(serial: SerialService, event_bus: EventBus, conductitivy: Conductivity):
    return ConductivityService(serial, event_bus, conductitivy)

def mount_water_pump_sensor_service(serial: SerialService, event_bus: EventBus, water_pump: WaterPump):
    return WaterPumpService(serial, event_bus, water_pump)

def mount_clock_sensor_service(serial: SerialService, clock: Clock):
    return ClockService(serial, clock)

def mount_dispatcher() -> MqttRouter:
    return MqttRouter(mqtt_routes)

def mount_mqtt(manager: SystemConfManager, dispatcher: MqttRouter) -> ClientRasp:
    sys_conf = manager.get_system_conf()
    mqtt_conf = sys_conf.mqtt

    return ClientRasp(
        mqtt_conf.host,
        mqtt_conf.port,
        mqtt_conf.username,
        mqtt_conf.password,
        mqtt_conf.rasp_id,
        dispatcher
    )
