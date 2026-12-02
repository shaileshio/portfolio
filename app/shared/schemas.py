from pydantic import BaseModel, ConfigDict, Field


class DetailResponse(BaseModel):
    detail: str


class PaginationParams(BaseModel):
    limit: int = Field(default=10, ge=1, le=100)
    offset: int = Field(default=0, ge=0)


class PaginationMeta(BaseModel):
    model_config = ConfigDict(
        frozen=True,
        extra="forbid",
    )

    total: int
    remaining: int

    has_more: bool

    next_offset: int | None
    previous_offset: int | None


class PaginatedResponse(BaseModel):
    pagination: PaginationMeta
