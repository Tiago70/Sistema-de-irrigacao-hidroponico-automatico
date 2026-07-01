from datetime import datetime
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from core.database import Base

class Measurements(Base):
    __tablename__ = 'measurements'

    id: Mapped[int] = mapped_column(primary_key=True)
    device_id: Mapped[str] = mapped_column(String(64))
    sensor_name: Mapped[str] = mapped_column(String(64))
    value: Mapped[float] = mapped_column()
    date_time: Mapped[datetime] = mapped_column()