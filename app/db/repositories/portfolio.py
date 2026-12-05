from typing import TypedDict, Unpack
from uuid import UUID

from sqlalchemy import exists, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import User
from app.shared.pagination import paginate
from app.shared.schemas import PaginationMeta

from ..models import Portfolio


class PortfolioData(TypedDict):
    user_id: UUID

    name: str
    slug: str
    title: str
    description: str | None


class PortfolioRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def exists(self, id: UUID, user_id: UUID) -> bool:
        stmt = select(exists().where(Portfolio.id == id, Portfolio.user_id == user_id))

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

    async def create(self, **data: Unpack[PortfolioData]) -> Portfolio:
        portfolio = Portfolio(**data)

        self._session.add(portfolio)
        await self._session.flush()

        return portfolio

    async def list(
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

    async def get_by_id(self, id: UUID, user_id: UUID) -> Portfolio | None:
        stmt = select(Portfolio).where(Portfolio.id == id, User.id == user_id)

        return await self._session.scalar(stmt)
