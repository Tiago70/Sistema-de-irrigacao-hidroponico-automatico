"""
Arquivo para padronizar os tipos de eventos que podem ocorrer no sistema
"""

from dataclasses import dataclass, field
from schemas.notification import Notification
from datetime import datetime

@dataclass
class Event:
    """ Classe base para eventos. """
    pass

@dataclass
class NotificationCreated(Event):
    """ Padrão utilizado para quando notificação é criada """
    notification: Notification
    created_at: datetime = field(default_factory=datetime.now)