from datetime import datetime
from models.measurements import Measurements
from sqlalchemy.orm import Session

class MeasurementsRepository:
    def __init__(self, session: Session):
        self.session = session

    def add_measurement(
            self,
            device_id: str,
            value: float,
            sensor_name: str,
            dt: datetime
    ) -> Measurements:
        measurement = Measurements(
            device_id=device_id,
            value=value,
            sensor_name=sensor_name,
            date_time=dt
        )
        self.session.add(measurement)
        return measurement