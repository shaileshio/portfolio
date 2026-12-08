from typing import Literal

from app.db.schemas import ImmutableBaseModel


class HealthResponse(ImmutableBaseModel):
    status: Literal["ok"]


class HealthReadyResponse(ImmutableBaseModel):
    status: Literal["ok"]
    database: Literal["connected"]


class HealthReadyErrorResponse(ImmutableBaseModel):
    status: Literal["error"]
    database: Literal["disconnected"]
