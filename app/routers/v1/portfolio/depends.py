from typing import Annotated

from fastapi import Depends

from app.db.depends import AsyncSessionDep
from app.db.repositories import PortfolioRepository
from app.services.portfolio.service import PortfolioService


def get_portfolio_service(session: AsyncSessionDep) -> PortfolioService:
    return PortfolioService(session, PortfolioRepository(session))


type PortfolioServiceDep = Annotated[PortfolioService, Depends(get_portfolio_service)]
