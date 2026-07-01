"""
Codigo responsável por representar todos os sensores do sistema
"""

from errors.mqtt_errors import InvalidRangeError

class Clock:
    def __init__(self) -> None:
        self.code = 'R'
        self._commands = {
            'read': '',
        }

    def get_read_command(self) -> str:
        return self._commands["read"]
    
class Conductivity:
    def __init__(self, min: float, max: float) -> None:
        self.min = min
        self.max = max

        self.code = 'C'
        self._commands = {
            'read': '',
        }
    
    def is_low(self, value: float) -> bool:
        return value < self.min
    
    def is_high(self, value: float) -> bool:
        return value > self.max

    def update_range(self, min: float | None = None, max: float | None = None):
        if min and self.max < min:
            raise InvalidRangeError
        
        if max and self.min > max:
            raise InvalidRangeError
        
        self.min = min if min else self.min
        self.max = max if max else self.max

    def get_read_command(self) -> str:
        return self._commands["read"]    
    
class Temperature:
    def __init__(self, min: float, max: float) -> None:
        self.min = min
        self.max = max

        self.code = 'T'
        self._commands = {
            'read': '',
        }

    def is_low(self, value: float) -> bool:
        return value < self.min
    
    def is_high(self, value: float) -> bool:
        return value > self.max

    def update_range(self, min: float | None = None, max: float | None = None) -> None:
        if min and self.max < min:
            raise InvalidRangeError
        
        if max and self.min > max:
            raise InvalidRangeError
        
        self.min = min if min else self.min
        self.max = max if max else self.max

    def get_read_command(self) -> str:
        return self._commands["read"]
    
class WaterPump:
    def __init__(self) -> None:
        self.code = 'B'
        self._commands = {
            'read': '',
            'on': '1',
            'off': '0'
        }

    def get_read_command(self) -> str:
        return self._commands["read"]

    def get_turn_on_command(self) -> str:
        return self._commands["on"]

    def get_turn_off_command(self) -> str:
        return self._commands["off"]