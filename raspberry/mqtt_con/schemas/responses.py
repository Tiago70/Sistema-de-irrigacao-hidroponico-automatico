"""
Arquivo para guardar os tipos de respostas eviados para o servidor mqtt
"""

from pydantic import BaseModel
from typing import Any

class FieldError(BaseModel):
    """ Utilizado para listar campos faltantes em requisções """
    field:   str
    message: str

class ErrorDetail(BaseModel):
    code:    str
    message: str

    # só presente em erros de validação (pydantic)
    fields:  list[FieldError] | None = None

class Response(BaseModel):
    success: bool
    error: ErrorDetail | None = None
    body: dict[str, Any] | None = None