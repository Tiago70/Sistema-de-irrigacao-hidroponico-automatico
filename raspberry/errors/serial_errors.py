"""
Código resposável por guardar todas os erros relacionados
à comunicação serial
"""

from .rasp_error import RaspInternalError

class NoSerialConnectionError(RaspInternalError):
    """Erro para quando não houver uma conexão serial ativa"""
    pass

class IncompleteSerialMessageError(RaspInternalError):
    """Erro para mensagens incompletas vindas do serial"""
    pass

class ErrorReturnedByArduino(RaspInternalError):
    """Erro para quando o arduino enviar uma mensagem de erro"""
    pass

class NoResponseError(RaspInternalError):
    """
    Erro para quando não houver uma resposta do arduino
    (Tempo de resposta excedido)
    """
    pass