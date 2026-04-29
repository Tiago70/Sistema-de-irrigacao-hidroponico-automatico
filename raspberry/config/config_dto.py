"""
Mapeamento das configurações do sistema
"""

from pydantic import BaseModel

# --------------- Configuração dos sensores ---------------

class IntervalRange(BaseModel):
    min: float
    max: float

class TemperatureConfig(BaseModel):
    intervals: dict[str, list[int]]
    range: IntervalRange

class ConductivityConfig(BaseModel):
    intervals: dict[str, list[int]]
    range: IntervalRange

class WaterPumpConfig(BaseModel):
    intervals: dict[str, list[int]]

class SensorsConfig(BaseModel):
    temperature:  TemperatureConfig
    conductivity: ConductivityConfig
    water_pump:   WaterPumpConfig

class AppConfig(BaseModel):
    name:        str
    description: str
    sensors:     SensorsConfig


# ---------------- Condigurações do sistema ----------------

class SerialConfig(BaseModel):
    port: str
    baudrate: int
    timeout: int

class MQTTConfig(BaseModel):
    host: str
    port: int
    username: str
    password: str
    rasp_id: str

class SystemConfig(BaseModel):
    mqtt: MQTTConfig
    serial: SerialConfig