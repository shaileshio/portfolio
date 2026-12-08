from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Portfolio, User
from app.db.repositories import PortfolioRepository
from app.shared.schemas import PaginationMeta
from app.shared.utils import generate_slug, generate_suffix

from .errors import PortfolioAlreadyExistsError, PortfolioNotFoundError
from .schemas import PortfolioCreate, PortfolioUpdate


class PortfolioService:
    def __init__(
        self,
        session: AsyncSession,
        portfolio_repo: PortfolioRepository,
    ) -> None:
        self._session = session
        self._portfolio_repo = portfolio_repo

    async def create_portfolio(self, user: User, data: PortfolioCreate) -> Portfolio:

        # Check portfolio name is exist for a user scope or not
        if await self._portfolio_repo.name_exists(user.id, data.name):
            raise PortfolioAlreadyExistsError

        slug = generate_slug(data.name.strip())

        if await self._portfolio_repo.slug_exists(slug):
            slug += "-" + generate_suffix(6)

        portfolio = await self._portfolio_repo.create(
            user_id=user.id, slug=slug, **data.model_dump()
        )

        await self._session.commit()

        return portfolio

    async def list_portfolios(
        self, user: User, limit: int = 10, offset: int = 0
    ) -> tuple[list[Portfolio], PaginationMeta]:
        return await self._portfolio_repo.get_all(user.id, limit, offset)

    async def get_portfolio_by_id(self, user: User, portfolio_id: UUID) -> Portfolio:
        portfolio = await self._portfolio_repo.get_by_id(user.id, portfolio_id)

        if not portfolio:
            raise PortfolioNotFoundError

        return portfolio

    async def update_portfolio(
        self, user: User, portfolio_id: UUID, data: PortfolioUpdate
    ) -> Portfolio:
        portfolio = await self._portfolio_repo.get_by_id(user.id, portfolio_id)

        if not portfolio:
            raise PortfolioNotFoundError

        updated_portfolio = self._portfolio_repo.update_portfolio(
            portfolio, **data.model_dump()
        )

        await self._session.commit()
        await self._session.refresh(updated_portfolio)

        return updated_portfolio

    async def delete_portfolio(self, user: User, portfolio_id: UUID) -> None:
        portfolio = await self._portfolio_repo.get_by_id(user.id, portfolio_id)

        if not portfolio:
            raise PortfolioNotFoundError

        await self._portfolio_repo.delete(portfolio)
        await self._session.commit()
