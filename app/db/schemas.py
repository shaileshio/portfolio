from pydantic import BaseModel, ConfigDict


class BaseSchema(BaseModel):
    """Common base for application schemas."""

    model_config = ConfigDict(
        extra="forbid",
    )


class MutableBaseModel(BaseSchema):
    """Pydantic model with validated attribute assignment."""

    model_config = ConfigDict(
        validate_assignment=True,
    )


class ImmutableBaseModel(BaseSchema):
    """Pydantic model that prevents attribute reassignment."""

    model_config = ConfigDict(
        frozen=True,
    )


class ORMBaseModel(BaseSchema):
    """Pydantic model that supports ORM object validation."""

    model_config = ConfigDict(
        from_attributes=True,
    )


class ImmutableORMBaseModel(ORMBaseModel):
    """Immutable Pydantic model supporting ORM validation."""

    model_config = ConfigDict(
        frozen=True,
    )
