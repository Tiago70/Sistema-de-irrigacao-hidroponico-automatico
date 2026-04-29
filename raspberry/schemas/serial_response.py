from dataclasses import dataclass

@dataclass
class ResponseError:
    """Padrão para mensagens de erro"""
    error_type: str
    message: str

@dataclass
class SerialResponse:
    """Padrão para respostas vindas serial"""
    success: bool
    payload: str | None = None
    error: ResponseError | None = None