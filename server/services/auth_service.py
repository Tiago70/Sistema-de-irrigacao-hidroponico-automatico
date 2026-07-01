from sqlalchemy.orm import Session

from security import password as psw
from .user_service import UserService
from schemas.errors.user import NotFoundException, UnauthorizedException

class AuthService:
    def __init__(self, session: Session) -> None:
        self.session = session
        self.user_service = UserService(session)

    def login(self, email: str, password: str):
        try:
            user = self.user_service.get_user_by_email(email)
        except NotFoundException:
            raise UnauthorizedException("User or password is incorrect")
        
        if not psw.verify(user.password, password):
            raise UnauthorizedException("User or password is incorrect")
        
        return user
    
    def singup(self, email: str, password: str, device_id: str):
        return self.user_service.add_new_user(email, password, device_id)
        