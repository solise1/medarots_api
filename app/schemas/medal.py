from pydantic import BaseModel, ConfigDict, Field, NonNegativeInt, PositiveInt


class _MedalBase(BaseModel):
    name: str = Field(examples=["Kraken"])
    japanese: str = Field(examples=["クラーケン"])


class MedalRead(_MedalBase):
    model_config = ConfigDict(from_attributes=True)

    id: PositiveInt


class MedalCreate(_MedalBase):
    pass


class MedalUpdate(_MedalBase):
    name: str | None = None
    japanese: str | None = None


class MedalPaginatedList(BaseModel):
    medals: list[MedalRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
