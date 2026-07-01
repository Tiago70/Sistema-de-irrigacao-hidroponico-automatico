from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends

from core.database import get_db
from services.auth_service import AuthService
from schemas.requests.auth import UserSingup, UserLogin
from security.auth import create_access_token

router = APIRouter(prefix="", tags=["auth"])

@router.post("/signup")
def signup(
    user: UserSingup,
    session: Annotated[Session, Depends(get_db)],
    ):
    auth_service = AuthService(session)
    new_user = auth_service.singup(user.email, user.password, user.device_id)
    return {
        "new_user": {
            "id": new_user.id,
            "email": new_user.email
            }
        }

@router.post("/login")
def login(
    user: UserLogin,
    session: Annotated[Session, Depends(get_db)],
    ):
    auth_service = AuthService(session)
    current_user = auth_service.login(user.email, user.password)
    access_token = create_access_token(str(current_user.id))

    return {"token": access_token}