"""
Código responsável por garantir atomicidado ao acessar o serial,
formatar a mensaem a ser enviada e retornar uma mensagem de resposta
"""

from arduino_serial.ioserial import IoSerial
from threading import Lock
import asyncio

class SerialService():
    def __init__(self, serial: IoSerial) -> None:
        self.serial = serial
        self.locking = Lock()

    def _execute_command(self, message: str) -> str:
        with self.locking:
            self.serial.send(message)
            return self.serial.get()

    async def execute(self, sensor_id: str, action: str = '') -> str:
        message = f'{sensor_id} {action}' if action else sensor_id

        return await asyncio.to_thread(
            self._execute_command,
            message
        )