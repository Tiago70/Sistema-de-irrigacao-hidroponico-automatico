from enum import IntEnum
from typing import Any, TypeVar
from pydantic import BaseModel, ValidationError, Field, model_validator
from datetime import datetime

import uuid

from schemas.errors.mqtt import ResponseStatusException, MQTTValidationException

class MQTTMessage(BaseModel):
    """ Classe base para mensagens MQTT. """
    pass

# ----------------------------------------
# Objetos para notificações
# ----------------------------------------
class MQTTNotificationTypes(IntEnum):
    ERROR_NOTIFICATION = 0
    WARNING_NOTIFICATION = 1
    DATA_NOTIFICATION = 2

class NotificationMessage(MQTTMessage):
    """ Mensagem de notificação genérica. """
    type: MQTTNotificationTypes
    created_at: datetime
    device_id: str

# colocar um campo de indentificação depois junto com um mapa
class DataMessage(NotificationMessage):
    """ Mensagem do tipo notificação de medição. """
    current_value: float
    sensor_name: str

class WarningMessage(NotificationMessage):
    """ Mensagem do tipo notificação de aviso. """
    sensor_name: str
    value: float
    description: str

class ErrorMessage(NotificationMessage):
    """ Mensagem do tipo notificação de erro. """
    description: str
    code: str

def to_notification(data: dict[str, Any]) -> NotificationMessage:
    NOTIFICATION_TYPE_MAP = {
        MQTTNotificationTypes.ERROR_NOTIFICATION: ErrorMessage,
        MQTTNotificationTypes.WARNING_NOTIFICATION: WarningMessage,
        MQTTNotificationTypes.DATA_NOTIFICATION: DataMessage
    }

    try:
        notification_type = data.get("type")
        if notification_type is None:
            raise MQTTValidationException("Notification type is required")

        notification_class = NOTIFICATION_TYPE_MAP.get(notification_type)
        if not notification_class:
            raise MQTTValidationException(f"Unknown notification type: {notification_type}")

        return notification_class(**data)
    except ValidationError as e:
        errors = e.errors()
        # cabe uma melhoria
        raise MQTTValidationException(
            str(
                [{"field": error['loc'][0], "message": error['msg']} for error in errors]
            )
        )

# ----------------------------------------
# Objetos para respostas
# ----------------------------------------
class MQTTResponseTypes(IntEnum):
    ERROR_RESPONSE = 0
    SENSOR_STATUS_RESPONSE = 1
    SENSOR_DATA_RESPONSE = 2
    UPDATE_INTERVAL_RESPONSE = 3
    UPDATE_RANGE_RESPONSE = 4

class FieldError(BaseModel):
    field:   str
    message: str

class ErrorResponse(BaseModel):
    code: str
    message: str
    fields:  list[FieldError] | None = None

T = TypeVar('T')

class Response(MQTTMessage):
    type: MQTTResponseTypes

class SensorStatusResponse(MQTTMessage):
    value: float
    next_run: int
    send_at: str    # data e hora em formato iso

class SensorDataResponse(SensorStatusResponse):
    max_value: float | None = None
    min_value: float | None = None
    intervals: dict[str, list[int]]

class UpdateIntervalResponse(MQTTMessage):
    remaining_time: int

class UpdateRangeResponse(MQTTMessage):
    pass

class MQTTResponse(Response):
    response_id: str
    success: bool
    error: ErrorResponse | None = None
    data: dict[str, Any] = {}

    @model_validator(mode='after')
    def validade(self):
        if self.success and self.error:
            raise ValueError("Response cannot be successful and contain an error.")
        if not self.success and not self.error:
            raise ValueError("Failed response must contain an error.")
        # if self.success and not self.data:
        #     raise ValueError("Successful response must contain a body.")
        
        return self
        
    def raise_for_status(self):
        if not self.success and self.error:
            if self.error.fields:
                raise ResponseStatusException(
                    self.error.message,
                    self.error.code,
                    details=[
                        {"field": f.field, "message": f.message}
                        for f in self.error.fields
                    ]
                )
            
            raise ResponseStatusException(self.error.message, self.error.code)

# ----------------------------------------
# Objetos para requisições
# ----------------------------------------
class MQTTRequest(MQTTMessage):
    request_id: str = Field(default_factory=lambda: str(uuid.uuid4()))

class SensorStatusRequest(MQTTRequest):
    pass

class UpdateRangeRequest(MQTTRequest):
    min: float | None = None
    max: float | None = None
        
class UpdateIntervalRequest(MQTTRequest):
    interval_name: str
    new_value: list[int]

def to_response(data: dict[str, Any]) -> MQTTResponse:
    try:
        return MQTTResponse(**data)
    
    except ValidationError as e:
        errors = e.errors()
        # cabe uma melhoria
        raise MQTTValidationException(
            str(
                [{"field": error['loc'][0], "message": error['msg']} for error in errors]
            )
        )