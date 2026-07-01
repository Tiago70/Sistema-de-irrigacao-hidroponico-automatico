from .base import AppException

class ServerException(AppException):
    """Classe base para erros por parte do servidor"""
    std_msg = "An unexpected error occurred. Please try again later."
    std_code = "UNEXPECTED_ERROR"
    def __init__(self, message = std_msg, code = std_code):
        super().__init__(message, code)

class ExternalServiceError(ServerException):
    def __init__(self):
        message = (
            "An error occurred while communicating with an external service. "
            "Please try again later."
        )
        code = "EXTERNAL_SERVICE_ERROR"
        super().__init__(message, code)