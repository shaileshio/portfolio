from typing import Annotated, cast
from uuid import UUID

from fastapi import APIRouter, Query

from app.db.models import Portfolio
from app.shared.depends import CurrentUserDep
from app.shared.schemas import MetaResponse, PaginationParams

from .depends import PortfolioServiceDep
from .schemas import (
    PaginatedPortfolioResponse,
    PortfolioCreate,
    PortfolioResponse,
    PortfolioUpdate,
)

router = APIRouter(prefix="/portfolios", tags=["Portfolios"])


@router.post("", response_model=PortfolioResponse)
async def create_portfolio(
    user: CurrentUserDep,
    data: PortfolioCreate,
    service: PortfolioServiceDep,
) -> Portfolio:
    return await service.create_portfolio(user, data)


@router.get("")
async def list_portfolios(
    user: CurrentUserDep,
    service: PortfolioServiceDep,
    query: Annotated[PaginationParams, Query()],
) -> PaginatedPortfolioResponse:
    portfolios, pagination = await service.list_portfolios(
        user, limit=query.limit, offset=query.offset
    )

    return PaginatedPortfolioResponse(
        portfolios=cast(list[PortfolioResponse], portfolios),
        meta=MetaResponse(pagination=pagination),
    )


@router.get("/{id}", response_model=PortfolioResponse)
async def get_portfolio_by_id(
    user: CurrentUserDep, id: UUID, service: PortfolioServiceDep
) -> Portfolio:
    return await service.get_portfolio_by_id(id, user.id)


@router.put("/{id}", response_model=PortfolioResponse)
async def update_portfolio_by_id(
    user: CurrentUserDep, id: UUID, data: PortfolioUpdate, service: PortfolioServiceDep
) -> Portfolio:
    return await service.update_portfolio(user, id, data)
