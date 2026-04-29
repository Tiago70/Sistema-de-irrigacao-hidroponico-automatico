import asyncio
import sys

# necessário para rodar no windows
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
    mount_sensor_manager,
    mount_dispatcher,
    mount_mqtt
)
from events import NotificationCreated
from scheduler import Command

# aqui um serial fake para rodar sem um arduino
from fake_serial import create_fake_serial

async def main():
    # Criando as dependências
    bus = mount_event_bus()
    scheduler = mount_scheduler()

    config = mount_config_manager()
    # serial = mount_serial(config)     # serial real
    serial = create_fake_serial()

    temperature = mount_temp_sensor(config, serial, bus)
    conductivity = mount_condut_sensor(config, serial, bus)
    water_pump = mount_water_pump(serial, bus)

    sensor_manager = mount_sensor_manager(temperature, conductivity, water_pump)
    dispatcher = mount_dispatcher()
    mqtt = mount_mqtt(config, dispatcher)
    
    # Ligações
    dispatcher.add_dependency(sensor_manager)
    dispatcher.add_dependency(scheduler)
    dispatcher.add_dependency(config)

    bus.subscribe(NotificationCreated, mqtt.notify)

    # adicionei os nomes das task diretamente aqui, futuramente é melhor
    # guardar isso dentro do sensor.
    # talvez seja melhor guardar o intervalo do sensor dentro dele também,
    # mas por hora, vou deixar assim
    sensor_conf = config.get_sensor_conf()
    scheduler.add_task(Command(
        "read",
        temperature.measure,
        sensor_conf.sensors.temperature.intervals["read"]
        ))
    
    scheduler.add_task(Command(
        "read",
        conductivity.measure,
        sensor_conf.sensors.conductivity.intervals["read"]
        ))
    
    scheduler.add_tasks([
        Command(
            "off",
            water_pump.turn_on,
            sensor_conf.sensors.water_pump.intervals["on"]
        ),
        Command(
            "on",
            water_pump.turn_off,
            sensor_conf.sensors.water_pump.intervals["off"]
        )
    ])

    await asyncio.gather(
        mqtt.connect(),
        scheduler.start_tasks()
    )

if __name__ == "__main__":
    asyncio.run(main())