"""
Codigo responsavel por registrar as rotas e suas dependencias para
o controlador MQTT.
"""

import inspect
import json
from typing import Any, Awaitable, Callable, get_type_hints
from pydantic import ValidationError

from errors.rasp_error import RaspInternalError
from errors.mqtt_errors import MQTTError, InvalidBodyError
from errors.mqtt_errors import (
    InvalidJsonError,
    MissingBodyError,
    RouteNotFoundError
)

from schemas.requests import MQTTRequest
from schemas.responses import Response, MQTTResponse, ErrorResponse, ResponsesType

class MqttRouteRegistry:
    def __init__(self):
        self.commands: dict[str, Callable[..., Awaitable[Response]]] = {}

    def registry(self, route: str):
        def decorator(fn: Callable[..., Awaitable[Response]]):
            self.commands[route] = fn
            return fn

        return decorator


class MqttRouter:
    def __init__(self, routes: MqttRouteRegistry):
        self._commands = routes.commands
        self._dependencies: dict[type, Any] = {}

    def add_dependency(self, instance: Any):
        self._dependencies[type(instance)] = instance

    def _resolve_dependencies(self, fn: Callable, body: Any | None) -> dict[str, Any]:
        hints = get_type_hints(fn)
        kwargs: dict[str, Any] = {}

        for name, type_ in hints.items():
            if inspect.isclass(type_) and issubclass(type_, MQTTRequest):
                if body is None:
                    raise MissingBodyError(f"Missing body for the parameter type: {type_}")

                kwargs[name] = type_(**body)
                continue

            if type_ in self._dependencies:
                kwargs[name] = self._dependencies[type_]

        return kwargs
    
    def _aenter_middleware(self, req: dict) -> MQTTRequest:
        return MQTTRequest(**req)
    
    def _aexit_middleware(self, res: Response, req: MQTTRequest) -> MQTTResponse:
        return MQTTResponse(
            type=res.type,
            response_id=req.request_id,
            success=True,
            data=res.model_dump(exclude={"type"}),
        )

    def _internal_error_middleware(
        self,
        erro: RaspInternalError,
        req: MQTTRequest
    ) -> MQTTResponse:
        return MQTTResponse(
            type=ResponsesType.ERROR_RESPONSE,
            response_id=req.request_id,
            success=False,
            error=ErrorResponse(
                code=erro.code,
                message=erro.message,
            )
        )
    
    def _mqtt_error_middleware(self, erro: MQTTError, req: MQTTRequest):
        return MQTTResponse(
            type=ResponsesType.ERROR_RESPONSE,
            response_id=req.request_id,
            success=False,
            error=ErrorResponse(
                code=erro.code,
                message=erro.message,
                fields=erro.fields
            )
        )

    async def dispatch(self, route: str, raw_payload: str) -> MQTTResponse:
        try:
            body = json.loads(raw_payload)
            req = self._aenter_middleware(body)

        except json.JSONDecodeError:
            # se não conseguiu transformar, então está sem id de requisição
            error = InvalidJsonError
            return MQTTResponse(
                type=ResponsesType.ERROR_RESPONSE,
                response_id='Unknow',
                success=False,
                error=ErrorResponse(
                    code=error.code,
                    message=error.message
                )
            )
        
        except ValidationError as e:
            # se ocorreu um erro de validação da requisição, então também está sem id
            error = InvalidBodyError(e)
            return MQTTResponse(
                type=ResponsesType.ERROR_RESPONSE,
                response_id='Unknow',
                success=False,
                error=ErrorResponse(
                    code=error.code,
                    message=error.message,
                    fields=error.fields
                )
            )
        
        if route not in self._commands:
            return self._mqtt_error_middleware(RouteNotFoundError(route), req)

        try:
            fn = self._commands[route]
            kwargs = self._resolve_dependencies(fn, body)
            res = await fn(**kwargs)
            return self._aexit_middleware(res, req)
        
        except ValidationError as e:
            return self._mqtt_error_middleware(InvalidBodyError(e), req)
        
        except MQTTError as e:
            return self._mqtt_error_middleware(e, req)
        
        except RaspInternalError as e:
            return self._internal_error_middleware(e, req)
        
        except Exception as e:
            # se necessário, colocar o erro em logs aqui
            import traceback
            print(traceback.format_exc())
            return self._internal_error_middleware(RaspInternalError(), req)

mqtt_routes = MqttRouteRegistry()