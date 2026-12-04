from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Portfolio, User
from app.db.repositories import PortfolioRepository
from app.shared.schemas import PaginationMeta


class PortfolioService:
    def __init__(
        self,
        session: AsyncSession,
        portfolio_repo: PortfolioRepository,
    ) -> None:
        self._session = session
        self._portfolio_repo = portfolio_repo

    async def list_portfolios(
        self, user: User, limit: int = 10, offset: int = 0
    ) -> tuple[list[Portfolio], PaginationMeta]:
        return await self._portfolio_repo.list(user.id, limit, offset)
