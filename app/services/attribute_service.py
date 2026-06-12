from pydantic import BaseModel, Field


class AttributeBase(BaseModel):
    name: str = Field(examples=["Fight"])
    japanese: str = Field(examples=["かくとう"])
    english: str = Field(
        title="Official English translation",
        examples=["Grapple"],
    )


class M2CoreAttributeRead(AttributeBase):
    id: int


class M2CoreAttributeCreate(AttributeBase):
    pass


class M2CoreAttributeUpdate(AttributeBase):
    name: str | None = None
    japanese: str | None = None
    english: str | None = None
