from fastapi import status

from app.core.exceptions.errors import ConflictError, NotFoundError


class PortfolioNotFoundError(NotFoundError):
    def __init__(
        self,
        detail: str = "Portfolio not found",
        *,
        code: str = "portfolio_not_found",
        status: int = status.HTTP_404_NOT_FOUND,
    ) -> None:
        super().__init__(detail, code=code, status=status)


class PortfolioAlreadyExistsError(ConflictError):
    def __init__(
        self,
        detail: str = "Portfolio already exists",
        *,
        code: str = "portfolio_exists",
        status: int = status.HTTP_409_CONFLICT,
    ) -> None:
        super().__init__(detail, code=code, status=status)
