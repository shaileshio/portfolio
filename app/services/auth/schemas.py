from datetime import datetime
from uuid import UUID

from pydantic import EmailStr

from app.db.schemas import ImmutableBaseModel, ORMBaseModel


class UserRegister(ImmutableBaseModel):
    email: EmailStr
    password: str
    confirm_password: str


class UserResponse(ORMBaseModel):
    id: UUID
    email: EmailStr
    is_active: bool
    is_verified: bool
    updated_at: datetime


class UserLogin(ImmutableBaseModel):
    email: EmailStr
    password: str


class UserLogout(ImmutableBaseModel):
    refresh_token: str


class TokenRefresh(ImmutableBaseModel):
    refresh_token: str


class TokenResponse(ImmutableBaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class UserSessionResponse(ORMBaseModel):
    id: UUID
    session_expires_at: datetime
    last_seen_at: datetime | None
    user_agent: str | None
    created_at: datetime


class UserSessionListResponse(ImmutableBaseModel):
    sessions: list[UserSessionResponse]
