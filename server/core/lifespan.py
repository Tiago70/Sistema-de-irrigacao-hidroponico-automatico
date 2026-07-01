import os
import asyncio
from contextlib import asynccontextmanager, suppress
from fastapi import FastAPI


from mqtt.client import MQTTClient
from mqtt.mqtt_handle import MQTTHandle
from mqtt.event_processor import EventProcessor
from mqtt.mqtt_service import MQTTService
from mqtt.schemas import MQTTResponse, NotificationMessage

from .database import db_session
from services.events_service import EventsService

MQTT_BROKER = os.environ["MQTT_BROKER"]
MQTT_PORT = int(os.environ["MQTT_PORT"])
MQTT_USERNAME = os.environ["MQTT_USERNAME"]
MQTT_PASSWORD = os.environ["MQTT_PASSWORD"]

mqtt_client = MQTTClient(MQTT_BROKER, MQTT_PORT, MQTT_USERNAME, MQTT_PASSWORD)
mqtt_service = MQTTService(mqtt_client)
mqtt_handle = MQTTHandle()
events_service = EventsService(db_session)
event_processor = EventProcessor(events_service)

mqtt_client.set_on_message(mqtt_handle._on_message)
mqtt_handle.register(MQTTResponse, mqtt_service._handle_response)
mqtt_handle.register(NotificationMessage, event_processor.process_event)

@asynccontextmanager
async def lifespan(app: FastAPI):
    mqtt_task = asyncio.create_task(mqtt_client.connect())

    yield

    mqtt_task.cancel()
    with suppress(asyncio.CancelledError):
        await mqtt_task

def get_mqtt_service():
    return mqtt_service