"""
Encapsulamento da lógica de criação dos objetos e dependecias
"""

from config import SystemConfManager
from arduino_serial import SerialService, IoSerial, SerialConnection
from events import EventBus
from scheduler import Scheduler
from sensors import Temperature, Conductivity, WaterPump

# aqui irá causar import circular caso inverta a ordem, futuramente 
# separe o método de conversão do SensorManager para eliminar esse problema
from mqtt_con import ClientRasp, MqttRouter, mqtt_router
from services import SensorManager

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

def mount_scheduler() -> Scheduler:
    return Scheduler()

def mount_temp_sensor(
        manager: SystemConfManager,
        serial: SerialService,
        bus: EventBus
    ) -> Temperature:
    sys_conf = manager.get_sensor_conf()
    temp = sys_conf.sensors.temperature

    return Temperature(temp.range.min, temp.range.max, serial, bus)

def mount_condut_sensor(
        manager: SystemConfManager,
        serial: SerialService,
        bus: EventBus
    ) -> Conductivity:
    sys_conf = manager.get_sensor_conf()
    cond = sys_conf.sensors.conductivity

    return Conductivity(cond.range.min, cond.range.max, serial, bus)

def mount_water_pump(
        serial: SerialService,
        bus: EventBus
    ) -> WaterPump:
    return WaterPump(serial, bus)

def mount_sensor_manager(
        temperature: Temperature, 
        conductivity: Conductivity, 
        water_pump: WaterPump
    ) -> SensorManager:
    return SensorManager(temperature, conductivity, water_pump)

def mount_dispatcher() -> MqttRouter:
    return mqtt_router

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