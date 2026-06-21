from pydantic import BaseModel, Field, PositiveInt


class LegTypeBase(BaseModel):
    name: str = Field(examples=["Flying"])
    japanese: str = Field(examples=["飛行"])


class LegTypeRead(LegTypeBase):
    id: PositiveInt


class LegTypeCreate(LegTypeBase):
    pass


class LegTypeUpdate(LegTypeBase):
    name: str | None = None
    japanese: str | None = None


class LegTypePaginatedList(BaseModel):
    leg_types: list[LegTypeRead]
    total: int
    offset: int
    limit: int
    has_more: bool
