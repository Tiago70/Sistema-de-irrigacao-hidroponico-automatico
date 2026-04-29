from .registry import mqtt_router

from services import SensorManager
from ..schemas.responses import Response
from ..schemas.requests import GetDataRequest, UpdateIntervalRequest, UpdateRangeRequest
from ..schemas.errors import IntervalNotFoundError

from scheduler.rtscheduler import Scheduler
from config.manager import SystemConfManager

# ---------- Rotas para o sensor de temperatura ----------

@mqtt_router.registry('sensors/temperature/get')
async def get_temp_value(sensor_manager: SensorManager) -> Response:
    temp = sensor_manager.temperature
    current_value = await temp.read()

    return sensor_manager.convert(current_value)

@mqtt_router.registry('sensors/temperature/intervals/set')
async def update_temp_interval(
    intervals: UpdateIntervalRequest, scheduler: Scheduler,
    sys_conf: SystemConfManager
    ) -> Response:
    conf = sys_conf.get_sensor_conf()
    interval = conf.sensors.temperature.intervals.get(intervals.interval_name)

    if not interval:
        raise IntervalNotFoundError(intervals.interval_name, "temperature")
    
    conf.sensors.temperature.intervals[intervals.interval_name] = intervals.new_value

    sys_conf.update_sensor_conf(conf)
    remaining_time = await scheduler.update_interval(intervals.interval_name, intervals.new_value)

    return Response(success=True, body={"remaining_time": remaining_time})

@mqtt_router.registry('sensors/temperature/range/set')
async def update_temp_range(
    range: UpdateRangeRequest, sensor_manager: SensorManager,
    sys_conf: SystemConfManager
    )-> Response:
    conf = sys_conf.get_sensor_conf()
    temp_range = conf.sensors.temperature.range
    
    if range.min:
        temp_range.min = range.min
    if range.max:
        temp_range.max = range.max

    sys_conf.update_sensor_conf(conf)
    temp = sensor_manager.temperature
    temp.edit_range(range.min, range.max)
    
    return Response(success=True) 

# ---------- Rotas para o sensor de condutividade ----------

@mqtt_router.registry('sensors/conductivity/get')
async def get_conduct_value(sensor_manager: SensorManager) -> Response:
    conduct = sensor_manager.conductivity
    current_value = await conduct.read()

    return sensor_manager.convert(current_value)

@mqtt_router.registry('sensors/conductivity/intervals/set')
async def update_conduct_interval(
    intervals: UpdateIntervalRequest, scheduler: Scheduler,
    sys_conf: SystemConfManager
    ) -> Response:
    conf = sys_conf.get_sensor_conf()
    interval = conf.sensors.conductivity.intervals.get(intervals.interval_name)

    if not interval:
        raise IntervalNotFoundError(intervals.interval_name, "conductivity")
    
    conf.sensors.conductivity.intervals[intervals.interval_name] = intervals.new_value
    sys_conf.update_sensor_conf(conf)
    remaining_time = await scheduler.update_interval(intervals.interval_name, intervals.new_value)

    return Response(success=True, body={"remaining_time": remaining_time})

@mqtt_router.registry('sensors/conductivity/range/set')
async def update_conduct_range(range: UpdateRangeRequest, sensor_manager: SensorManager) -> Response:
    conduct = sensor_manager.conductivity
    conduct.edit_range(range.min, range.max)
    
    return Response(success=True) 

# ---------- Rotas para a bomba de água ----------

@mqtt_router.registry('sensors/water_pump/get')
async def get_pump_value(sensor_manager: SensorManager) -> Response:
    pump = sensor_manager.water_pump
    current_value = await pump.read()

    return sensor_manager.convert(current_value)

@mqtt_router.registry('sensors/water_pump/intervals/set')
async def update_pump_interval(
    intervals: UpdateIntervalRequest, scheduler: Scheduler,
    sys_conf: SystemConfManager
    ) -> Response:
    conf = sys_conf.get_sensor_conf()
    interval = conf.sensors.water_pump.intervals.get(intervals.interval_name)

    if not interval:
        raise IntervalNotFoundError(intervals.interval_name, "water_pump")
    
    conf.sensors.water_pump.intervals[intervals.interval_name] = intervals.new_value
    sys_conf.update_sensor_conf(conf)
    remaining_time = await scheduler.update_interval(intervals.interval_name, intervals.new_value)

    return Response(success=True, body={"remaining_time": remaining_time})

# ---------- Rota genérica para pegar vários valores de uma vez ----------

@mqtt_router.registry('sensors/get')
async def get_values(sensors: GetDataRequest, sensor_manager: SensorManager) -> Response:
    responses = {}
    for sensor_code in sensors.targets:
        res = await sensor_manager.get_value(sensor_code)

        if res.success and res.body:
            responses[sensor_code] = res.body["payload"]

        else: 
            return Response(success=False, body={"message": f"Erro reading sensor {sensor_code}"})

    return Response(success=True, body=responses)