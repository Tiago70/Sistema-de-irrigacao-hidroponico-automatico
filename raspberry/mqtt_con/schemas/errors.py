"""
Arquivo utilizado para mapear e padronizar os erros que 
podem ocorrer durante o processamento das requisições
"""

from pydantic_core import ValidationError
from .responses import Response, ErrorDetail, FieldError

def parse_validation_error(e: ValidationError) -> list[FieldError]:
    fields = []
    for error in e.errors():
        field   = ".".join(str(loc) for loc in error["loc"])
        message = error["msg"]
        fields.append(FieldError(field=field, message=message))
    return fields

class MqttError(Exception):
    code: str
    message: str

    def to_response(self) -> Response:
        return Response(success=False, error=ErrorDetail(message=self.message, code=self.code))
    
class InvalidJsonError(MqttError):
    def __init__(self):
        self.code    = "INVALID_JSON"
        self.message = "The data submitted must be a valid JSON."

class RouteNotFoundError(MqttError):
    def __init__(self, route: str):
        self.code = "ROUTE_NOT_FOUND"
        self.message = f"Route '{route}' not found"

class InvalidBodyError(MqttError):
    def __init__(self, validation_error: ValidationError):
        self.code = "INVALID_BODY"
        self.message = f"invalid body"
        self._fields = parse_validation_error(validation_error)

    def to_response(self) -> Response:
        return Response(
            success=False,
            error=ErrorDetail(
                code=self.code,
                message=self.message,
                fields=self._fields
            )
        )
    
class MissingBodyError(MqttError):
    def __init__(self):
        self.code    = "MISSING_BODY"
        self.message = "This route requires a body, but none was sent"

class InvalidRangeError(MqttError):
    def __init__(self):
        self.code = "INVALID_RANGE"
        self.message = "The min value cannot be greater than the max value."

class IntervalNotFoundError(MqttError):
    def __init__(self, interval: str, sensor: str):
        self.code = "INTERVAL_NOT_FOUND"
        self.message = f"Interval '{interval}' not found for sensor '{sensor}'"

class InternalServerError(MqttError):
    def __init__(self):
        self.code = "INTERNAL_ERROR"
        self.message = "Internal server error"