from fastapi import status

from app.core.exceptions.errors import NotFoundError


class PortfolioNotFoundError(NotFoundError):
    def __init__(
        self,
        detail: str = "Portfolio not found",
        *,
        code: str = "portfolio_not_found",
        status: int = status.HTTP_404_NOT_FOUND,
    ) -> None:
        super().__init__(detail, code=code, status=status)
