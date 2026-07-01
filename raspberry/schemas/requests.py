"""
Arquivo utilizado mapear e padronizar os dados de entrada
das requisicoes vindas do mqtt.
"""

from pydantic import BaseModel, model_validator
from errors.mqtt_errors import InvalidRangeError, MissingBodyError

class MQTTRequest(BaseModel):
    """Classe de dados padrao para qualquer requisicao vinda do mqtt."""
    request_id: str

class GetDataRequest(MQTTRequest):
    """
    Padrao usado para pegar os valores de varios sensores ou o
    estado atual da bomba de agua.
    """
    targets: list[str]

    @model_validator(mode="after")
    def remove_duplicates(self):
        self.targets = list(set(self.targets))
        return self

class UpdateRangeRequest(MQTTRequest):
    """Padrao para modificar os parametros minimos e maximos dos sensores."""
    min: float | None = None
    max: float | None = None

    @model_validator(mode="after")
    def validate_range(self):
        if self.min is None and self.max is None:
            raise MissingBodyError("At least one minimum and maximum value must be provided.")

        if self.min is not None and self.max is not None and self.min > self.max:
            raise InvalidRangeError()

        return self

class UpdateIntervalRequest(MQTTRequest):
    """Padrao utilizado para atualizar o intervalo de um sensor."""
    interval_name: str
    new_value: list[int]
    
    @model_validator(mode="after")
    def validate_interval(self):
        if len(self.new_value) == 0:
            # lançar erro de verificação
            pass

        for interval in self.new_value:
            if interval < 0:
                # lançar erro
                pass

        return self