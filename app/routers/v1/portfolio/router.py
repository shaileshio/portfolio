from typing import Annotated, cast
from uuid import UUID

from fastapi import APIRouter, Query, status

from app.db.models import Portfolio
from app.services.portfolio.schemas import (
    PaginatedPortfolioResponse,
    PortfolioCreate,
    PortfolioResponse,
    PortfolioUpdate,
)
from app.shared.depends import CurrentUserDep
from app.shared.schemas import MetaResponse, PaginationParams

from .depends import PortfolioServiceDep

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


@router.get("/{portfolio_id}", response_model=PortfolioResponse)
async def get_portfolio_by_id(
    user: CurrentUserDep, portfolio_id: UUID, service: PortfolioServiceDep
) -> Portfolio:
    return await service.get_portfolio_by_id(user, portfolio_id)


@router.put("/{portfolio_id}", response_model=PortfolioResponse)
async def update_portfolio_by_id(
    user: CurrentUserDep,
    portfolio_id: UUID,
    data: PortfolioUpdate,
    service: PortfolioServiceDep,
) -> Portfolio:
    return await service.update_portfolio(user, portfolio_id, data)


@router.delete(
    "/{portfolio_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_portfolio_by_id(
    user: CurrentUserDep,
    portfolio_id: UUID,
    service: PortfolioServiceDep,
) -> None:
    return await service.delete_portfolio(user, portfolio_id)
