"""
Cria um serial falso para rodar o sistema sem precisar 
de um arduino de verdade, ele simula o comportamento de um serial real
"""

from arduino_serial.ioserial import SerialPort, IoSerial
from arduino_serial.service import SerialService
from unittest.mock import Mock

def create_fake_serial():
    # futuramente, adicione mais funcionalidades para simular
    # melhor o comportamento do serial, como simular erros,
    # valors aleatórios, etc.
    fake_serial = Mock(spec=SerialPort)

    fake_serial.readline.return_value = b'1=23.4\n'
    fake_serial.write.return_value = None
    fake_serial.reset_input_buffer.return_value = None
    fake_serial.open.return_value = None
    fake_serial.close.return_value = None

    return SerialService(IoSerial(fake_serial))