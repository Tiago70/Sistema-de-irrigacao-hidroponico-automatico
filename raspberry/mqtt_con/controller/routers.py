from datetime import datetime
from .registry import mqtt_routes

from schemas.requests import (
    GetDataRequest,
    UpdateIntervalRequest,
    UpdateRangeRequest,
)

from sensors.sensors_service import (
    ClockService,
    ConductivityService,
    TemperatureService,
    WaterPumpService
)

from schemas.responses import (
    SensorStatusResponse,
    UpdateIntervalResponse,
    UpdateRangeResponse
)

from errors.mqtt_errors import IntervalNotFoundError
from scheduler.rtscheduler import Scheduler
from config.manager import SystemConfManager

# ---------- Rotas para o sensor de temperatura ----------

@mqtt_routes.registry('sensors/temperature/get')
async def get_temp_value(
        temperature: TemperatureService,
        scheduler: Scheduler
    ) -> SensorStatusResponse:

    value = await temperature.get()

    return SensorStatusResponse(
        value=value,
        next_run=scheduler.get_task_status(temperature.name)
    )

@mqtt_routes.registry('sensors/temperature/intervals/set')
async def update_temp_interval(
        temperature: TemperatureService,
        intervals: UpdateIntervalRequest,
        scheduler: Scheduler,
        sys_conf: SystemConfManager
    ) -> UpdateIntervalResponse:

    conf = sys_conf.get_sensor_conf()
    interval = conf.sensors.temperature.intervals.get(intervals.interval_name)

    if not interval:
        raise IntervalNotFoundError(intervals.interval_name, temperature.name)
    
    conf.sensors.temperature.intervals[intervals.interval_name] = intervals.new_value

    sys_conf.update_sensor_conf(conf)
    remaining_time = await scheduler.update_interval(
        temperature.name,
        intervals.interval_name,
        intervals.new_value
    )

    return UpdateIntervalResponse(remaining_time=remaining_time)

@mqtt_routes.registry('sensors/temperature/range/set')
async def update_temp_range(
        temperature: TemperatureService,
        range: UpdateRangeRequest,
        sys_conf: SystemConfManager
    )-> UpdateRangeResponse:

    temperature.update_range(range.min, range.max)

    conf = sys_conf.get_sensor_conf()
    temp_range = conf.sensors.temperature.range
    
    temp_range.min = range.min or temp_range.min
    temp_range.max = range.max or temp_range.max

    sys_conf.update_sensor_conf(conf)
    
    return UpdateRangeResponse()

# ---------- Rotas para o sensor de condutividade ----------

@mqtt_routes.registry('sensors/conductivity/get')
async def get_conduct_value(
        conductivity: ConductivityService,
        scheduler: Scheduler
    ) -> SensorStatusResponse:

    value = await conductivity.get()

    return SensorStatusResponse(
        value=value,
        next_run=scheduler.get_task_status(conductivity.name)
    )

@mqtt_routes.registry('sensors/conductivity/intervals/set')
async def update_conduct_interval(
        conductivity: ConductivityService,
        intervals: UpdateIntervalRequest,
        scheduler: Scheduler,
        sys_conf: SystemConfManager
    ) -> UpdateIntervalResponse:

    conf = sys_conf.get_sensor_conf()
    interval = conf.sensors.conductivity.intervals.get(intervals.interval_name)

    if not interval:
        raise IntervalNotFoundError(intervals.interval_name, conductivity.name)
    
    conf.sensors.conductivity.intervals[intervals.interval_name] = intervals.new_value

    sys_conf.update_sensor_conf(conf)
    remaining_time = await scheduler.update_interval(
        conductivity.name,
        intervals.interval_name,
        intervals.new_value
    )

    return UpdateIntervalResponse(remaining_time=remaining_time)

@mqtt_routes.registry('sensors/conductivity/range/set')
async def update_conduct_range(
        conductivity: ConductivityService,
        range: UpdateRangeRequest,
        sys_conf: SystemConfManager
    )-> UpdateRangeResponse:

    conductivity.update_range(range.min, range.max)
    
    conf = sys_conf.get_sensor_conf()
    conduct_range = conf.sensors.conductivity.range
    
    conduct_range.min = range.min or conduct_range.min
    conduct_range.max = range.max or conduct_range.max

    sys_conf.update_sensor_conf(conf)
    
    return UpdateRangeResponse()

# ---------- Rotas para a bomba de água ----------

@mqtt_routes.registry('sensors/water_pump/get')
async def get_pump_value(
        water_pump: WaterPumpService,
        scheduler: Scheduler
    ) -> SensorStatusResponse:

    value = await water_pump.get()

    return SensorStatusResponse(
        value=value,
        next_run=scheduler.get_task_status(water_pump.name)
    )

@mqtt_routes.registry('sensors/water_pump/intervals/set')
async def update_pump_interval(
        water_pump: WaterPumpService,
        intervals: UpdateIntervalRequest,
        scheduler: Scheduler,
        sys_conf: SystemConfManager
    ) -> UpdateIntervalResponse:

    conf = sys_conf.get_sensor_conf()
    interval = conf.sensors.water_pump.intervals.get(intervals.interval_name)

    if not interval:
        raise IntervalNotFoundError(intervals.interval_name, water_pump.name)
    
    conf.sensors.water_pump.intervals[intervals.interval_name] = intervals.new_value

    sys_conf.update_sensor_conf(conf)
    remaining_time = await scheduler.update_interval(
        water_pump.name,
        intervals.interval_name,
        intervals.new_value
    )

    return UpdateIntervalResponse(remaining_time=remaining_time)

# ---------- Rota genérica para pegar vários valores de uma vez ----------

# @mqtt_routes.registry('sensors/get')
# async def get_values(
#     sensors: GetDataRequest,
#     ) -> Response:
#     responses = {}
#     for sensor_code in sensors.targets:
#         res = await sensor_manager.get_value(sensor_code)

#         if res.success and res.body:
#             responses[sensor_code] = res.body["payload"]

#         else: 
#             return Response(
#                 response_id=req.request_id,
#                 success=False,
#                 type=ResponseType.SENSOR_STATUS_RESPONSE,
#                 body={"message": f"Erro reading sensor {sensor_code}"}
#             )

#     return Response(
#         response_id=req.request_id,
#         success=True,
#         type=ResponseType.SENSOR_STATUS_RESPONSE,
#         body=responses
#     )
