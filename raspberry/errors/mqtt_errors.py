"""
Erros relacionados ao processamento das mensagens MQTT.
"""

from pydantic import ValidationError
from schemas.responses import FieldError

def parse_validation_error(error: ValidationError) -> list[FieldError]:
    fields: list[FieldError] = []

    for item in error.errors():
        field = ".".join(str(loc) for loc in item["loc"])
        message = item["msg"]
        fields.append(FieldError(field=field, message=message))

    return fields


class MQTTError(Exception):
    """Erro base para falhas do fluxo MQTT."""

    code = "MQTT_ERROR"
    message = "An MQTT error occurred."
    fields: list[FieldError] | None = None

    def __init__(
        self,
        message: str | None = None,
        code: str | None = None,
        fields: list[FieldError] | None = None,
    ):
        self.message = message or self.message
        self.code = code or self.code
        self.fields = fields
        super().__init__(self.message)


class InvalidJsonError(MQTTError):
    code = "INVALID_JSON"
    message = "The data submitted must be a valid JSON."


class RouteNotFoundError(MQTTError):
    code = "ROUTE_NOT_FOUND"

    def __init__(self, route: str):
        super().__init__(f"Route '{route}' not found.")


class InvalidBodyError(MQTTError):
    code = "INVALID_BODY"
    message = "Invalid body."

    def __init__(self, validation_error: ValidationError):
        self.validation_error = validation_error
        super().__init__(
            message=self.message,
            code=self.code,
            fields=parse_validation_error(validation_error),
        )


class MissingBodyError(MQTTError):
    code = "MISSING_BODY"
    message = "This route requires a body, but none was sent."


class InvalidRangeError(MQTTError):
    code = "INVALID_RANGE"
    message = "The minimum value cannot be greater than the maximum value, and vice versa."


class IntervalNotFoundError(MQTTError):
    code = "INTERVAL_NOT_FOUND"

    def __init__(self, interval: str, sensor: str):
        super().__init__(f"Interval '{interval}' not found for sensor '{sensor}'.")


class InternalServerError(MQTTError):
    code = "INTERNAL_ERROR"
    message = "Internal server error."
