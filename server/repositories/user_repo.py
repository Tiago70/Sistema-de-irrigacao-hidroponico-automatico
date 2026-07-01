from sqlalchemy import select
from sqlalchemy.orm import Session
from models.users import Users

class UserRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_user_by_id(self, user_id: int) -> Users | None:
        stmt = select(Users).where(Users.id == user_id)
        return self.session.scalars(stmt).first()

    def get_user_by_email(self, email: str) -> Users | None:
        stmt = select(Users).where(Users.email == email)
        return self.session.scalars(stmt).first()

    def add_user(self, email: str, password: str) -> Users:
        user = Users(email=email, password=password)

        self.session.add(user)
        return user