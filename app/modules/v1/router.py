from fastapi import APIRouter

from .auth.router import router as auth_router
from .portfolio.router import router as portfolio_router

router = APIRouter()

ROUTERS: list[APIRouter] = [
    auth_router,
    portfolio_router,
]

# for router in ROUTERS:
#     router.include_router(router)

router.include_router(auth_router)
router.include_router(portfolio_router)
