from pydantic import BaseModel, ConfigDict, Field, NonNegativeInt, PositiveInt


class _LegTypeBase(BaseModel):
    name: str = Field(examples=["Flying"])
    japanese: str = Field(examples=["飛行"])


class LegTypeRead(_LegTypeBase):
    model_config = ConfigDict(from_attributes=True)

    id: PositiveInt


class LegTypeCreate(_LegTypeBase):
    pass


class LegTypeUpdate(_LegTypeBase):
    name: str | None = None
    japanese: str | None = None


class LegTypePaginatedList(BaseModel):
    leg_types: list[LegTypeRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
