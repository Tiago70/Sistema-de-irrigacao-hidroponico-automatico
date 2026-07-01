import asyncio
from asyncio import Future
from typing import Any
from schemas.errors.user import TimeoutException
from .client import MQTTClient
from .schemas import (
    MQTTRequest,
    SensorStatusRequest,
    UpdateIntervalRequest,
    UpdateRangeRequest,
    MQTTResponse,
    SensorStatusResponse,
    UpdateRangeResponse,
    UpdateIntervalResponse,
)

class MQTTService:
    # qualquer coisa, substituir a tipagem por um protocolo
    def __init__(self, mqtt_client: MQTTClient):
        self.mqtt_client = mqtt_client
        self.pending: dict[str, Future] = {}
        
    async def _request(self, topic: str, request: MQTTRequest):
        promise: Future[MQTTResponse[Any]] = Future()
        self.pending[request.request_id] = promise

        await self.mqtt_client.publish(topic, request.model_dump_json(exclude_none=True))

        try:
            response = await asyncio.wait_for(promise, timeout=8)
            response.raise_for_status()
            return response.data

        except asyncio.TimeoutError:
            self.pending.pop(request.request_id, None)
            raise TimeoutException(
                "The equipment response time expired. "
                "Please check your equipment connection and try again."
            )

    async def update_sensor_interval(
        self,
        device_id: str,
        sensor_id: str,
        command_name: str,
        new_interval: list[int]
    ):
        topic = f"{device_id}/sensors/{sensor_id}/intervals/set"
        request = UpdateIntervalRequest(
            interval_name=command_name,
            new_value=new_interval
        )

        res = await self._request(topic, request)
        return UpdateIntervalResponse(**res)

    async def get_sensor_status(self, device_id: str, sensor_id: str):
        topic = f"{device_id}/sensors/{sensor_id}/get"
        request = SensorStatusRequest()

        res = await self._request(topic, request)
        print(res)
        return SensorStatusResponse(**res)

    async def update_range(
        self,
        device_id: str,
        sensor_id: str,
        min: float | None = None,
        max: float | None = None
    ):
        topic = f"{device_id}/sensors/{sensor_id}/range/set"
        request = UpdateRangeRequest(
            min=min,
            max=max
        )
        
        res = await self._request(topic, request) 
        return UpdateRangeResponse(**res)
    
    async def _handle_response(self, response: MQTTResponse):
        request_id = response.response_id
        promise = self.pending.pop(request_id, None)

        if promise is None:
            return

        if not promise.done():
            promise.set_result(response)