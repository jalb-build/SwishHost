from pydantic import BaseModel, EmailStr
from typing import Optional


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class RefreshTokenRequest(BaseModel):
    refreshToken: str


class Token(BaseModel):
    token: str
    refreshToken: str


class TokenData(BaseModel):
    user_id: Optional[int] = None
    email: Optional[str] = None
