from typing import Annotated, cast

from fastapi import APIRouter, Query

from app.shared.depends import CurrentUserDep
from app.shared.schemas import MetaResponse, PaginationParams

from .depends import PortfolioServiceDep
from .schemas import PaginatedPortfolioResponse, PortfolioResponse

router = APIRouter(prefix="/portfolios", tags=["Portfolios"])


@router.get(
    "/",
    summary="List all portfolios",
)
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
