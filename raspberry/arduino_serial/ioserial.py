"""
Código responsável por executar o fluxo de comunicação
serial entre o raspberry e o arduino.

Deve garantir que a integridade da mensagem recebida.

Deve lançar erros quando não for possível a comunicação
ou quando a mensagem recebida estiver com código de erro
"""

import serial
import time
from typing import Protocol
from errors.serial_errors import (
    ErrorReturnedByArduino,
    NoResponseError,
    NoSerialConnectionError,
    IncompleteSerialMessageError
    )

class SerialPort(Protocol):
    """ Interface para utilizar Mock """
    def readline(self) -> bytes: ...
    def write(self, data: bytes, /) -> int | None: ...
    def reset_input_buffer(self) -> None: ...
    def open(self) -> None: ...
    def close(self) -> None: ...
    is_open: bool

class SerialConnection():
    """ Representa uma conexão """
    def __init__(self, port: str, baudrate: int, timeout: int) -> None:
        self.port = port
        self.baudrate = baudrate
        self.timeout = timeout

    def connect(self) -> serial.Serial:
        connection = serial.Serial(
            self.port,
            self.baudrate,
            timeout=self.timeout)
        time.sleep(2)
        return connection

class IoSerial:
    """ Classe responsável pela comunicação serial """
    def __init__(self, connection: SerialPort):
        self.arduino = connection

    def _reconnect(self) -> bool:
        try:
            if self.arduino.is_open:
                self.arduino.close()
            self.arduino.open()
            time.sleep(2)
        except serial.SerialException:
            return False
        else:
            return True

    def _validate_response(self, response: str) -> None:
        if not response:
            raise NoResponseError("No response from the Arduino (Time expired)")
        if not response.endswith('\n'):
            raise IncompleteSerialMessageError("Incomplete message from the Arduino")

        if response[0] != '1':
            raise ErrorReturnedByArduino(f"Error returned by Arduino: {response}")

    def get(self) -> str:
        try:
            arduino_response = self.arduino.readline().decode('utf-8')
        except serial.SerialException:
            if self._reconnect():
                arduino_response = self.arduino.readline().decode('utf-8')
            else:
                raise NoSerialConnectionError("Without connection to the Arduino")

        self._validate_response(arduino_response)

        # se tudo ocorrer bem, separa o código de status da mensagem e retorna a mensagem
        message = arduino_response.split('=')[1]
        return message.replace('\n', '')

    def send(self, message: str):
        try:
            self.arduino.reset_input_buffer()
            self.arduino.write(f'{message}\n'.encode('utf-8'))
        except serial.SerialException as e:
            if not self._reconnect():
                raise NoSerialConnectionError("Without connection to the Arduino")
            self.arduino.write(f'{message}\n'.encode('utf-8'))