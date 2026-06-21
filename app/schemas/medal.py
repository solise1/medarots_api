from pydantic import BaseModel, Field, NonNegativeInt, PositiveInt


class MedalBase(BaseModel):
    name: str = Field(examples=["Kraken"])
    japanese: str = Field(examples=["クラーケン"])


class MedalRead(MedalBase):
    id: PositiveInt


class MedalCreate(MedalBase):
    pass


class MedalUpdate(MedalBase):
    name: str | None = None
    japanese: str | None = None


class MedalPaginatedList(BaseModel):
    medals: list[MedalRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
