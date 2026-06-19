from pydantic import BaseModel, Field


class AttributeBase(BaseModel):
    name: str = Field(examples=["Fight"])
    japanese: str = Field(examples=["かくとう"])
    english: str = Field(
        title="Official English translation",
        examples=["Grapple"],
    )


class AttributeRead(AttributeBase):
    id: int


class AttributeCreate(AttributeBase):
    pass


class AttributeUpdate(AttributeBase):
    name: str | None = None
    japanese: str | None = None
    english: str | None = None


class AttributePaginatedList(BaseModel):
    attributes: list[AttributeRead]
    total: int
    offset: int
    limit: int
    has_more: bool
