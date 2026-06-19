from pydantic import BaseModel, Field


class MedalBase(BaseModel):
    name: str = Field(examples=["Kraken"])
    japanese: str = Field(examples=["クラーケン"])
    english: str | None = Field(
        title="Official English translation",
        description="This field is optional because most games haven't been officially translated.",
        examples=["Squid"],
    )


class MedalRead(MedalBase):
    id: int


class MedalCreate(MedalBase):
    pass


class MedalUpdate(MedalBase):
    name: str | None = None
    japanese: str | None = None
    english: str | None = None


class MedalPaginatedList(BaseModel):
    actions: list[MedalRead]
    total: int
    offset: int
    limit: int
    has_more: bool
