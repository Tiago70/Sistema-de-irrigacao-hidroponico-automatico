from typing import Annotated
from fastapi import APIRouter, Depends

from core import MQTTService, get_mqtt_service
from security.auth import get_current_user
from models.users import Users
from schemas.requests.sensors import UpdateRange, UpdateInterval

router = APIRouter(prefix="/devices", tags=["sensors"])

@router.get("/{device_id}/sensors/{sensor_name}")
async def get_sensor_data(
        device_id: str,
        sensor_name: str,
        # user: Annotated[Users, Depends(get_current_user)],
        mqtt_service: Annotated[MQTTService, Depends(get_mqtt_service)]
    ):
    return await mqtt_service.get_sensor_status(device_id, sensor_name)

@router.patch("/{device_id}/sensors/{sensor_name}/range")
async def update_sensor_range(
        device_id: str,
        sensor_name: str,
        range: UpdateRange,
        # user: Annotated[Users, Depends(get_current_user)],
        mqtt_service: Annotated[MQTTService, Depends(get_mqtt_service)]
    ):
    
    return await mqtt_service.update_range(
        device_id, sensor_name, range.min, range.max
    )

@router.patch("/{device_id}/sensors/{sensor_name}/interval")
async def update_sensor_interval(
        device_id: str,
        sensor_name: str,
        interval: UpdateInterval,
        # user: Annotated[Users, Depends(get_current_user)],
        mqtt_service: Annotated[MQTTService, Depends(get_mqtt_service)]
    ):
    
    return await mqtt_service.update_sensor_interval(
        device_id, sensor_name, interval.name, interval.value
    )

@router.get("/me")
def get_current_user(
        current_user: Annotated[Users, Depends(get_current_user)]
    ):
    return current_user