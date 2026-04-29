from dataclasses import dataclass
from enum import IntEnum

class NotificationType(IntEnum):
    """ Representa o tipo de notificação, pode ser de erro ou de aviso """
    ERROR = 1
    WARNING = 2
    DATA = 3

@dataclass
class Notification:
    """ Padrão utilizado para criar notificações """
    type_: NotificationType
    message: str