from collections.abc import Callable
from contextlib import AbstractContextManager

from sqlalchemy.orm import Session
from datetime import datetime
from repositories.measurements_repo import MeasurementsRepository

class EventsService:
    def __init__(self, session_factory: Callable[[], AbstractContextManager[Session]]):
        self.factory = session_factory

    def add_measurement(self, device_id: str, value: float, sensor_name: str, dt: datetime):
        with self.factory() as session:
            meas_repo = MeasurementsRepository(session)
            
            new_user = meas_repo.add_measurement(device_id, value, sensor_name, dt)
            session.commit()
            return new_user