"""
Arquivo utilizado mapear e padronizar os dados de entrada 
das requisições vindas do mqtt
"""

from pydantic import BaseModel
from .errors import MissingBodyError, InvalidRangeError

class MqttRequest(BaseModel):
    """ Classe e dados padrão para qualquer requisição vindas do mqtt """
    pass

class GetDataRequest(MqttRequest):
    """
    Padrão usado para pegar os valores de vários sensores ou o 
    estado atual da bomba de água
    """
    targets: list[str]    # Códigos dos sensores a ser medido

    def __post_init__(self):
        # remove duplicatas se houver
        self.targets = list(set(self.targets))

class UpdateRangeRequest(MqttRequest):
    """ Padrão para modificar os parâmetros mínimos e máximos dos sensores """
    min: float | None = None
    max: float | None = None

    def __post_init__(self):
        if not self.min and not self.max:
            raise MissingBodyError
        
        if self.min and self.max:
            if self.min > self.max:
                raise InvalidRangeError

class UpdateIntervalRequest(MqttRequest):
    """ Padrão utilizado para atualizar o intervalo de um sensor """
    interval_name: str
    new_value: list[int]

    # se necessário, colocar uma verificação para colocar limites nos valores