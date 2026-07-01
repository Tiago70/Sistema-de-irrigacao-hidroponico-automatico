from .base import AppException

class MQTTException(AppException):
    """Classe base para erros por parte do cliente mqtt"""
    std_code = "MQTT_ERROR"
    def __init__(self, message: str, code = std_code):
        super().__init__(message, code)

class MQTTValidationException(AppException):
    """
    Erro de validação de mensagens interno para o mqtt
    
    Utilizado para quando não for possível sequer tranformar a resposta
    recebida em dados tipados do servidor
    """
    # se necessário mais tipos de erro de validação interno, criar ele no base
    def __init__(self, cause: str):
        msg = f"It was not possible to transform the request body: {cause}"
        code = "INVALID_BODY"
        super().__init__(msg, code)

class ResponseStatusException(MQTTException):
    """
    Erro para quando o status de sucesso vindo do mqtt for falso
    
    Utilizado para quando a mensagem foi transformada corretamente,
    mas trouxe consigo uma mensagem de erro
    """
    def __init__(self, message: str, code: str, details: list[dict] | None = None):
        # o código vindo do equipamento será reutilizado aqui
        super().__init__(message, code)
        self.details = details or []