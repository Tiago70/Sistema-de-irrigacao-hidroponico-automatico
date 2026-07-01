import asyncio
import sys

# necessario para rodar no windows
if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

from mount import (
    mount_config_manager,
    mount_serial,
    mount_event_bus,
    mount_scheduler,
    mount_temp_sensor,
    mount_condut_sensor,
    mount_water_pump,
    mount_temp_sensor_service,
    mount_condut_sensor_service,
    mount_water_pump_sensor_service,
    mount_dispatcher,
    mount_mqtt,
)
from events import Notification
from scheduler import Command

# aqui um serial fake para rodar sem um arduino
from fake_serial import create_fake_serial


async def main():
    # Criando as dependencias
    bus = mount_event_bus()
    scheduler = mount_scheduler(bus)

    config = mount_config_manager()
    # serial = mount_serial(config)     # serial real
    serial = create_fake_serial()

    temperature = mount_temp_sensor(config)
    conductivity = mount_condut_sensor(config)
    water_pump = mount_water_pump()
    
    temperature_service = mount_temp_sensor_service(serial, bus, temperature)
    conductivity_service = mount_condut_sensor_service(serial, bus, conductivity)
    water_pump_service = mount_water_pump_sensor_service(serial, bus, water_pump)

    dispatcher = mount_dispatcher()
    mqtt = mount_mqtt(config, dispatcher)

    # Ligacoes
    dispatcher.add_dependency(temperature_service)
    dispatcher.add_dependency(conductivity_service)
    dispatcher.add_dependency(water_pump_service)
    dispatcher.add_dependency(scheduler)
    dispatcher.add_dependency(config)

    bus.subscribe(Notification, mqtt.notify)

    sensor_conf = config.get_sensor_conf()
    scheduler.add_task(temperature_service.name, Command(
        "read",
        temperature_service.measure,
        sensor_conf.sensors.temperature.intervals["read"],
    ))

    scheduler.add_task(conductivity_service.name, Command(
        "read",
        conductivity_service.measure,
        sensor_conf.sensors.conductivity.intervals["read"],
    ))

    scheduler.add_tasks(water_pump_service.name, [
        Command(
            "off",
            water_pump_service.turn_on,
            sensor_conf.sensors.water_pump.intervals["on"],
        ),
        Command(
            "on",
            water_pump_service.turn_off,
            sensor_conf.sensors.water_pump.intervals["off"],
        ),
    ])

    await asyncio.gather(
        mqtt.connect(),
        scheduler.start_tasks(),
    )

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Sistema finalizado')