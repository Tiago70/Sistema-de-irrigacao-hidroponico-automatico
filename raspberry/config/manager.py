"""
Código responsável por realizar alterações no arquivo de configurações
"""

from pathlib import Path
from threading import Lock
import json
import os
from .config_dto import AppConfig, SystemConfig

class SystemConfManager:
    def __init__(
        self,
        sensor_config_path = "sensors.json",
        system_config_path = "system.json"
    ) -> None:
        # Lock já adicionado para caso futuramente precise editar o arquivo em
        # uma thread diferente
        self._lock = Lock()
        self._sensor_config = Path(__file__).resolve().parent / sensor_config_path
        self._system_config = Path(__file__).resolve().parent / system_config_path

    def get_sensor_conf(self) -> AppConfig:
        with self._lock:
            with self._sensor_config.open('r', encoding='utf-8') as file:
                config = json.load(file)
                return AppConfig(**config)

    def update_sensor_conf(self, conf: AppConfig):
        temp_path = self._sensor_config.with_suffix('.tmp')
        with self._lock:
            with temp_path.open('w') as file:
                json.dump(conf.model_dump(), file, indent=4)

            os.replace(temp_path, self._sensor_config)

    def get_system_conf(self) -> SystemConfig:
        with self._lock:
            with self._system_config.open('r', encoding='utf-8') as file:
                config = json.load(file)
                return SystemConfig(**config)