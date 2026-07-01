from .base import AppException

class ClientException(AppException):
    """Classe base para erros por parte do cliente"""
    std_msg = "definir erro do cliente"
    std_code = "BAD_REQUEST"
    def __init__(self, message = std_msg, code = std_code):
        super().__init__(message, code)

class ConflictException(ClientException):
    std_msg = "definir erro do cliente"
    std_code = "CONFLICT"
    def __init__(self, message = std_msg, code = std_code):
        super().__init__(message, code)

class NotFoundException(ClientException):
    std_code = "NOT_FOUND"
    def __init__(self, resource: str, code = std_code):
        super().__init__(f"{resource} not found", code)

class TimeoutException(ClientException):
    std_msg = "definir erro do cliente"
    std_code = "TIMEOUT"
    def __init__(self, message = std_msg, code = std_code):
        super().__init__(message, code)

class UnauthorizedException(ClientException):
    std_msg = "Unauthorized"
    std_code = "UNAUTHORIZED"
    def __init__(self, message = std_msg, code = std_code):
        super().__init__(message, code)