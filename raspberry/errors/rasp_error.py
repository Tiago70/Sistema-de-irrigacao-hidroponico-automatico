class RaspInternalError(Exception):
    """Erro base do sistema"""

    code: str = "INTERNAL_RASP_ERROR"
    message: str = "An internal raspberry error occurred."

    def __init__(self, message: str | None = None, code: str | None = None):
        self.message = message or self.message
        self.code = code or self.code
        super().__init__(self.message)
