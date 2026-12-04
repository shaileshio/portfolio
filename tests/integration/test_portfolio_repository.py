import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Portfolio, User
from app.db.repositories import PortfolioRepository

pytestmark = pytest.mark.integration


async def test_list_returns_only_portfolios_owned_by_user(
    session: AsyncSession,
) -> None:
    first_user = User(email="first@example.com", password_hash="hash")
    second_user = User(email="second@example.com", password_hash="hash")
    first_user_portfolio = Portfolio(
        user=first_user,
        name="First",
        slug="first",
        title="First portfolio",
    )
    second_user_portfolio = Portfolio(
        user=second_user,
        name="Second",
        slug="second",
        title="Second portfolio",
    )
    session.add_all([first_user, second_user, first_user_portfolio, second_user_portfolio])
    await session.flush()

    items, pagination = await PortfolioRepository(session).list(first_user.id)

    assert [portfolio.id for portfolio in items] == [first_user_portfolio.id]
    assert pagination.total == 1
