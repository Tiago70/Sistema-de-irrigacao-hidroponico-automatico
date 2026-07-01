class AppException(Exception):
    """
    Classe base para todos os erros deste sistema

    ### atributos

    `message`: mensagem descritiva da causa do erro

    `code`: código interno do erro
    """ 
    def __init__(self, message: str, code: str):
        self.message = message
        self.code = code
        super().__init__(message)