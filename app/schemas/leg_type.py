from pydantic import BaseModel, Field


class LegTypeBase(BaseModel):
    name: str = Field(examples=["Flying"])
    japanese: str = Field(examples=["飛行"])
    english: str | None = Field(
        title="Official English translation",
        examples=["Air"],
    )


class LegTypeRead(LegTypeBase):
    id: int


class LegTypeCreate(LegTypeBase):
    pass


class LegTypeUpdate(LegTypeBase):
    name: str | None = None
    japanese: str | None = None
    english: str | None = None


class LegTypePaginatedList(BaseModel):
    leg_types: list[LegTypeRead]
    total: int
    offset: int
    limit: int
    has_more: bool
