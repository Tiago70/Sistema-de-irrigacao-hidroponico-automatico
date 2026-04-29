"""
Código responsável por tratar qualquer erro que ocorrer
no serial, padronizar o retorno das mensagens recebidas
do arduino e garantir a atomicidade do acesso ao Serial. 
"""

from arduino_serial.ioserial import IoSerial
from threading import Lock
from errors.rasp_error import RaspInternalError
from schemas.serial_response import (
    SerialResponse as Response,
    ResponseError as Error
    )
import asyncio

class SerialService():
    def __init__(self, serial: IoSerial) -> None:
        self.serial = serial
        self.locking = Lock()

    def _send_command(self, message: str) -> Response:
        with self.locking:
            try:
                self.serial.send(message)
                data = self.serial.get()
                return Response(success=True, payload=data)

            except RaspInternalError as e:
                type = e.__class__.__name__
                message_error = e.__str__()

                return Response(
                    success=False,
                    error=Error(error_type=type, message=message_error)
                )

    async def execute(self, module_code: str, action: str = '') -> Response:
        message = f'{module_code} {action}' if action else module_code

        return await asyncio.to_thread(
            self._send_command,
            message
        )