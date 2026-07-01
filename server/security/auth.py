import os
from jose import jwt, JWTError, ExpiredSignatureError
from typing import Annotated
from datetime import datetime, timedelta, timezone
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.errors.user import UnauthorizedException
from services.user_service import UserService

KEY = os.environ["SECRET_KEY"]
ALGORITHM = os.environ["ALGORITHM"]
EXPIRATION_TIME_MINUTES = 30

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def get_current_user(
        token: Annotated[str, Depends(oauth2_scheme)],
        session: Annotated[Session, Depends(get_db)]
    ):
    try:
        payload = jwt.decode(token, KEY, algorithms=[ALGORITHM])
        user_id = payload.get("sub")

        if user_id is None:
            raise UnauthorizedException("Invalid token")
        
        user_service = UserService(session)

        # aqui está retornando o uruário direto do banco
        # ISSO É INSEGURO, POIS RETORNA A SENHA E TUDO
        # futuramente substituir por um schema de usuário adequado
        return user_service.get_user_by_id(user_id)
        
    except JWTError:
        raise UnauthorizedException("Invalid token")
    
def create_access_token(sub: str):
    payload = {
        "sub": sub,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=EXPIRATION_TIME_MINUTES),
        "iat": datetime.now(timezone.utc),
        "type": "access"
        }
    return jwt.encode(payload, KEY, algorithm=ALGORITHM)