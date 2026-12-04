from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.pagination import paginate
from app.shared.schemas import PaginationMeta

from ..models import Portfolio


class PortfolioRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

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
