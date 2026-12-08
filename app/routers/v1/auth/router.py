from typing import cast
from uuid import UUID

from fastapi import APIRouter, Request

from app.db.models.user import User
from app.services.auth.schemas import (
    TokenRefresh,
    TokenResponse,
    UserLogin,
    UserLogout,
    UserRegister,
    UserResponse,
    UserSessionListResponse,
    UserSessionResponse,
)
from app.shared.depends import CurrentUserDep
from app.shared.schemas import ResponseDetail

from .depends import AuthServiceDep

router = APIRouter(prefix="/auth", tags=["Authencation"])


@router.post("/register", response_model=UserResponse)
async def register(data: UserRegister, service: AuthServiceDep) -> User:
    return await service.create_active_user(
        data.email, data.password, data.confirm_password
    )


@router.post("/login")
async def login(
    request: Request, data: UserLogin, service: AuthServiceDep
) -> TokenResponse:
    return await service.create_jwt_tokens(request, data.email, data.password)


@router.post("/refresh")
async def refresh(
    request: Request, data: TokenRefresh, service: AuthServiceDep
) -> TokenResponse:
    return await service.rotate_refresh_token(request, data.refresh_token)


@router.get("/me")
async def get_me(request: Request, user: CurrentUserDep) -> UserResponse:
    return cast(UserResponse, user)


@router.get("/sessions")
async def list_sessions(
    user: CurrentUserDep, service: AuthServiceDep
) -> UserSessionListResponse:
    sessions = await service.list_active_sessions(user.id)

    return UserSessionListResponse(
        sessions=cast(list[UserSessionResponse], sessions),
    )


@router.get("/sessions/{session_id}")
async def get_session(
    user: CurrentUserDep, session_id: UUID, service: AuthServiceDep
) -> UserSessionResponse:
    session = await service.get_active_session(user.id, session_id)

    return cast(UserSessionResponse, session)


@router.post("/logout")
async def logout_current_session(
    request: Request, data: UserLogout, service: AuthServiceDep
) -> ResponseDetail:
    return await service.logout(request, data.refresh_token)
