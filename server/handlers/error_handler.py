from typing import Any, cast

from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from schemas.errors.base import AppException
from schemas.errors.user import (
    ClientException,
    ConflictException,
    NotFoundException,
    TimeoutException,
    UnauthorizedException,
)
from schemas.errors.server import ServerException, ExternalServiceError
from schemas.errors.mqtt import ResponseStatusException

def _create_http_error_response(status_code: int, message: str, detail: list | None = None):
    body: dict[str, Any] = {"message": message}

    if detail:
        body["detail"] = detail

    return JSONResponse(
        status_code=status_code,
        content=body
    )

def _create_error_response(exc: Any) -> JSONResponse:
    HTTP_CODE_MAP: dict[type[AppException], int] = {
        ClientException: 400,
        UnauthorizedException: 401,
        NotFoundException: 404,
        TimeoutException: 408,
        ConflictException: 409,
        ResponseStatusException: 424,
        ServerException: 500,
        ExternalServiceError: 502
    }

    if isinstance(exc, ResponseStatusException):
        status_code = HTTP_CODE_MAP.get(ResponseStatusException, 424)
        return _create_http_error_response(status_code, exc.message, exc.details)

    # leva em consideração todo os outros erros que mantem o mesmo padrão
    for exc_type, status_code in HTTP_CODE_MAP.items():
        if type(exc) is exc_type:
            return _create_http_error_response(status_code, exc.message)

    print("Um erro inesperado ocorreu e chegou até a borda", exc)
    std_error = ServerException()
    return _create_http_error_response(500, std_error.message)

def _validation_exception(exc: RequestValidationError):
    """ Padroniza erros de validação do pydantic """

    errors = [
        {"field": ".".join(str(l) for l in err["loc"]), "message": err["msg"]}
        for err in exc.errors()
    ]
    # return _create_http_error_response(422,)
    return JSONResponse(
        status_code=422,
        content={"error": {"details": errors, "code": "VALIDATION_ERROR"}}
    )

def error_handler(request: Request, exc: Exception) -> JSONResponse:
    if isinstance(exc, RequestValidationError):
        return _validation_exception(exc)
    
    return _create_error_response(exc)