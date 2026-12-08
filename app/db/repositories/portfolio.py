from typing import TypedDict, Unpack
from uuid import UUID

from sqlalchemy import exists, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import User
from app.db.models.portfolio._portfolio import PortfolioStatus
from app.shared.pagination import paginate
from app.shared.schemas import PaginationMeta

from ..models import Portfolio


class PortfolioCreateData(TypedDict):
    user_id: UUID

    name: str
    slug: str
    title: str
    description: str | None


class PortfolioUpdateData(TypedDict):
    name: str
    slug: str
    title: str
    description: str | None
    status: PortfolioStatus
    is_default: bool


class PortfolioRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def exists(self, user_id: UUID, portfolio_id: UUID) -> bool:
        stmt = select(
            exists().where(Portfolio.user_id == user_id, Portfolio.id == portfolio_id)
        )

        return bool(await self._session.scalar(stmt))

    async def name_exists(self, user_id: UUID, name: str) -> bool:
        stmt = select(
            exists().where(
                Portfolio.user_id == user_id,
                Portfolio.name == name,
            )
        )

        return bool(await self._session.scalar(stmt))

    async def slug_exists(self, slug: str) -> bool:
        stmt = select(exists().where(Portfolio.slug == slug))

        return bool(await self._session.scalar(stmt))

    async def create(self, **data: Unpack[PortfolioCreateData]) -> Portfolio:
        portfolio = Portfolio(**data)

        self._session.add(portfolio)
        await self._session.flush()

        return portfolio

    async def get_all(
        self, user_id: UUID, limit: int = 10, offset: int = 0
    ) -> tuple[list[Portfolio], PaginationMeta]:
        stmt = (
            select(Portfolio)
            .where(Portfolio.user_id == user_id)
            .order_by(Portfolio.updated_at)
        )

        items, pagination = await paginate(
            self._session, stmt, limit=limit, offset=offset
        )

        return items, pagination

    async def get_by_id(self, user_id: UUID, portfolio_id: UUID) -> Portfolio | None:
        stmt = select(Portfolio).where(User.id == user_id, Portfolio.id == portfolio_id)

        return await self._session.scalar(stmt)

    def update_portfolio(
        self, portfolio: Portfolio, /, **data: Unpack[PortfolioUpdateData]
    ) -> Portfolio:
        for key, value in data.items():
            setattr(portfolio, key, value)

        self._session.add(portfolio)

        return portfolio

    async def delete(self, portfolio: Portfolio) -> None:
        await self._session.delete(portfolio)
        await self._session.flush()
