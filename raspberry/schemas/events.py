"""
Arquivo para padronizar os tipos de eventos que podem ocorrer no sistema
"""

from enum import IntEnum
from pydantic import BaseModel, Field
from datetime import datetime

class NotificationTypes(IntEnum):
    ERROR_NOTIFICATION = 0
    WARNING_NOTIFICATION = 1
    DATA_NOTIFICATION = 2

class Event(BaseModel):
    """ Classe base para eventos. """
    pass

class Notification(Event):
    """ Classe base para notificações. """
    type: NotificationTypes
    created_at: str = Field(default_factory=lambda: datetime.now().isoformat())

class DataNotification(Notification):
    """ Notificação para interações dos sensores. """
    type: NotificationTypes = NotificationTypes.DATA_NOTIFICATION
    current_value: float    # será reutilizado para o valor da bomba de água
    sensor_name: str

class WarningNotification(Notification):
    """ Notificação para avisos. """
    type: NotificationTypes = NotificationTypes.WARNING_NOTIFICATION
    sensor_name: str
    value: float
    description: str

class ErrorNotification(Notification):
    """ Notificação para erros internos do sistema. """
    type: NotificationTypes = NotificationTypes.ERROR_NOTIFICATION
    description: str
    code: str