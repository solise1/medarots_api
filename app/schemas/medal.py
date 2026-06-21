from pydantic import BaseModel, Field, PositiveInt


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
    total: int
    offset: int
    limit: int
    has_more: bool
