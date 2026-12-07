from datetime import datetime
from uuid import UUID

from app.db.models.portfolio._portfolio import PortfolioStatus
from app.db.schemas import ImmutableBaseModel, ImmutableORMBaseModel
from app.shared.schemas import MetaResponse


class PortfolioCreate(ImmutableBaseModel):
    name: str
    title: str
    description: str | None


class PortfolioResponse(ImmutableORMBaseModel):
    id: UUID
    name: str
    slug: str
    title: str
    description: str
    status: PortfolioStatus
    is_default: bool
    created_at: datetime
    updated_at: datetime


class PaginatedPortfolioResponse(ImmutableBaseModel):
    portfolios: list[PortfolioResponse]
    meta: MetaResponse


class PortfolioUpdate(ImmutableBaseModel):
    name: str
    slug: str
    title: str
    description: str | None
    status: PortfolioStatus
    is_default: bool
