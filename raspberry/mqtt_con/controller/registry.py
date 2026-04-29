"""
Código responsável por registrar as rotas e suas dependências para 
o controlador MQTT.
"""

import json
import inspect
from typing import Callable, Awaitable, Any, get_type_hints
from pydantic import ValidationError

from ..schemas.requests import MqttRequest
from ..schemas.responses import Response, ErrorDetail
from ..schemas.errors import (
    RouteNotFoundError, MissingBodyError,
    InvalidBodyError, InvalidJsonError,
    InternalServerError, MqttError
)

class MqttRouter:
    def __init__(self):
        self._commands: dict[str, Callable[..., Awaitable[Response]]] = {}
        self._dependencies: dict[type, Any] = {}

    def add_dependency(self, instance: Any):
        self._dependencies[type(instance)] = instance

    def registry(self, route: str):
        def decorator(fn: Callable[..., Awaitable[Response]]):
            self._commands[route] = fn
            return fn
        return decorator

    def _resolve_dependencies(self, fn: Callable, body: Any | None) -> dict[str, Any]:
        hints  = get_type_hints(fn)
        kwargs: dict[str, Any] = {}

        # obs: parametros não tipados serão ignorados
        for name, type_ in hints.items():
            if inspect.isclass(type_) and issubclass(type_, MqttRequest):
                if body is None:
                    raise MissingBodyError()
                
                # irá lançar erros do pydantic caso o corpo não seja compativel
                kwargs[name] = type_(**body)
                continue

            if type_ in self._dependencies:
                kwargs[name] = self._dependencies[type_]

        return kwargs

    async def dispatch(self, route: str, raw_payload: str) -> Response:
        if route not in self._commands:
            return RouteNotFoundError(route).to_response()

        try:
            body = json.loads(raw_payload) if raw_payload != "{}" else None
            fn = self._commands[route]
            kwargs = self._resolve_dependencies(fn, body)
            return await fn(**kwargs)
        
        except json.JSONDecodeError:
            return InvalidJsonError().to_response()
        except ValidationError as e:
            return InvalidBodyError(e).to_response()
        except MqttError as e:
            return e.to_response()
        except Exception:
            return InternalServerError().to_response()

# Instancia global que será utilizado para registrar as rotas
mqtt_router = MqttRouter()