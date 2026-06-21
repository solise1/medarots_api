from pydantic import BaseModel, Field, PositiveInt


class AttributeBase(BaseModel):
    name: str = Field(examples=["Fight"])
    japanese: str = Field(examples=["かくとう"])


class AttributeRead(AttributeBase):
    id: PositiveInt


class AttributeCreate(AttributeBase):
    pass


class AttributeUpdate(AttributeBase):
    name: str | None = None
    japanese: str | None = None


class AttributePaginatedList(BaseModel):
    attributes: list[AttributeRead]
    total: int
    offset: int
    limit: int
    has_more: bool
