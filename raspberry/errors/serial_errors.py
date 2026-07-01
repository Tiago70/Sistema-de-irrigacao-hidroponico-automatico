"""
Código resposável por guardar todas os erros relacionados
à comunicação serial
"""

from .rasp_error import RaspInternalError

class NoSerialConnectionError(RaspInternalError):
    """Erro para quando não houver uma conexão serial ativa"""
    code = "NO_SERIAL_CONNECTION" 
    message = "No serial connection is active. Please check the connection and try again."

    def __init__(self):
        super().__init__(self.message, self.code)

class IncompleteSerialMessageError(RaspInternalError):
    """Erro para mensagens incompletas vindas do serial"""
    code = "INCOMPLETE_SERIAL_MESSAGE"
    message = "The serial message is incomplete. Please check the connection and try again."

    def __init__(self):
        super().__init__(self.message, self.code)

class ErrorReturnedByArduino(RaspInternalError):
    """Erro para quando o arduino enviar uma mensagem de erro"""
    code = "ERROR_RETURNED_BY_ARDUINO"

    def __init__(self, arduino_message_err: str):
        self.message = f"Error returned by Arduino: {arduino_message_err}"
        super().__init__(self.message, self.code)

class NoResponseError(RaspInternalError):
    """
    Erro para quando não houver uma resposta do arduino
    (Tempo de resposta excedido)
    """
    code = "NO_RESPONSE"
    message = "No response received from Arduino. Please check the connection and try again."

    def __init__(self):
        super().__init__(self.message, self.code)