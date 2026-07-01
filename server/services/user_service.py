from sqlalchemy.orm import Session

from security import password as psw
from repositories.user_repo import UserRepository
from repositories.device_repo import DeviceRepository
from schemas.errors.user import ConflictException, NotFoundException

class UserService:
    def __init__(self, session: Session) -> None:
        self.session = session
        self.user_repo = UserRepository(session)
        self.device_repo = DeviceRepository(session)

    def add_new_user(self, email: str, password: str, device_id: str):
        try:
            device = self.device_repo.get_device_by_id(device_id)
            if not device:
                raise NotFoundException("Device")
            
            user = self.user_repo.get_user_by_email(email)
            if user:
                raise ConflictException("A user is already registered, please login.")
            
            user = self.user_repo.add_user(email, psw.hash(password))
            user.devices.append(device)
            self.session.commit()
        except Exception as e:
            self.session.rollback()
            raise e

        return user
    
    def get_user_by_id(self, user_id: int):
        user = self.user_repo.get_user_by_id(user_id)
        if not user:
            raise NotFoundException("User")
        return user

    def get_user_by_email(self, email: str):
        user = self.user_repo.get_user_by_email(email)
        if not user:
            raise NotFoundException("User")
        return user