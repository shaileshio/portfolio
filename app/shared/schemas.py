from pydantic import BaseModel, Field

from app.db.schemas import ImmutableBaseModel


class ResponseDetail(BaseModel):
    detail: str


class PaginationParams(ImmutableBaseModel):
    limit: int = Field(default=10, ge=1, le=100)
    offset: int = Field(default=0, ge=0)


class PaginationMeta(ImmutableBaseModel):
    total: int
    remaining: int
    has_more: bool
    next_offset: int | None
    previous_offset: int | None


class ResponseMeta(BaseModel):
    pagination: PaginationMeta
