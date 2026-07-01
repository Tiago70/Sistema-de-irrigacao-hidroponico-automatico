from models.devices import Devices
from sqlalchemy import select

class DeviceRepository:
    def __init__(self, session):
        self.session = session

    def get_device_by_id(self, device_id: str) -> Devices | None:
        stmt = select(Devices).where(Devices.device_id == device_id)
        return self.session.scalars(stmt).first()