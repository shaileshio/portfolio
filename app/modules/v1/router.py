# app/modules/v1/router.py

from fastapi import APIRouter

from .auth.router import router as auth_router
from .portfolio.router import router as portfolio_router

router = APIRouter()

ROUTERS: tuple[APIRouter, ...] = (
    auth_router,
    portfolio_router,
)

for api_router in ROUTERS:
    router.include_router(api_router)
