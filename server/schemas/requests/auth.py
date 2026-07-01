from pydantic import BaseModel, EmailStr, Field

class UserSingup(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8)
    device_id: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8)