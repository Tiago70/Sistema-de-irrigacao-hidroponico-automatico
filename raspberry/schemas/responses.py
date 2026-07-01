"""
Tipos de respostas que serão enviadas ao receber um solicitação
"""

from pydantic import BaseModel, Field, model_serializer
from typing import Any
from datetime import datetime
from enum import IntEnum

class ResponsesType(IntEnum):
    ERROR_RESPONSE = 0
    SENSOR_STATUS_RESPONSE = 1
    SENSOR_DATA_RESPONSE = 2
    UPDATE_INTERVAL_RESPONSE = 3
    UPDATE_RANGE_RESPONSE = 4

class Response(BaseModel):
    """ Classe base para respostas """
    type: ResponsesType

    @model_serializer(mode='wrap')
    def serialize(self, handle):
        data = handle(self)

        # remove elementos vazios (não recursivo)
        return {
            k: v
            for k, v in data.items()
            if v != {} and v != None
        }

class FieldError(BaseModel):
    """ Utilizado para listar campos faltantes em requisções """
    field: str
    message: str

class ErrorResponse(BaseModel):
    """ Padrão para erros """
    code: str
    message: str

    # só presente em erros de validação (pydantic)
    fields:  list[FieldError] | None = None

class SensorStatusResponse(Response):
    """ Representa uma resposta contendo apenas o valor atual do sensor """
    type: int = ResponsesType.SENSOR_STATUS_RESPONSE
    value: float
    next_run: int
    send_at: str = Field(default_factory=lambda: datetime.now().isoformat())

class SensorDataResponse(SensorStatusResponse):
    """ Representa todas os dados do sensor """
    type: int = ResponsesType.SENSOR_DATA_RESPONSE
    max_value: float | None = None
    min_value: float | None = None
    intervals: dict[str, list[int]]

class UpdateIntervalResponse(Response):
    """ Resposta para quando atualizar um intervalo """
    type: int = ResponsesType.UPDATE_INTERVAL_RESPONSE
    remaining_time: int

class UpdateRangeResponse(Response):
    """ Resposta para quando atualizar uma faixa de valores (vazia) """
    type: int = ResponsesType.UPDATE_RANGE_RESPONSE

class MQTTResponse(Response):
    """ Representa um resposta do mqtt, todas as respostas devem ter esse formato """
    response_id: str
    success: bool
    error: ErrorResponse | None = None
    data: dict[str, Any] | None = None