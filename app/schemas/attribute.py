from pydantic import BaseModel, ConfigDict, Field, NonNegativeInt, PositiveInt


class _AttributeBase(BaseModel):
    name: str = Field(examples=["Fight"])
    japanese: str = Field(examples=["かくとう"])


class AttributeRead(_AttributeBase):
    model_config = ConfigDict(from_attributes=True)

    id: PositiveInt


class AttributeCreate(_AttributeBase):
    pass


class AttributeUpdate(_AttributeBase):
    name: str | None = None
    japanese: str | None = None


class AttributePaginatedList(BaseModel):
    attributes: list[AttributeRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
