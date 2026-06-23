from pydantic import BaseModel, ConfigDict, Field, NonNegativeInt, PositiveInt


class _MedarotBase(BaseModel):
    name: str = Field(examples=["Gaufbullet"])
    japanese: str = Field(examples=["ゴーフバレット"])
    male: bool
    motif: str = Field(examples=["Bat"])
    description: str | None = Field(
        examples=[
            "Unlike its predeccesor, CoffinBat, Gaufbullet attacks using anti-air missiles. Its arm parts are missile carriers and it has manipulator hands on its legs parts. Aside from that, Gaufbullet is a rather weak Medarot, but if wisely used it can be a threatening anti-air attacker."
        ]
    )

    designer_id: PositiveInt | None = None


class MedarotRead(_MedarotBase):
    model_config = ConfigDict(from_attributes=True)

    id: PositiveInt


class MedarotCreate(_MedarotBase):
    pass


class MedarotUpdate(_MedarotBase):
    name: str | None = None
    japanese: str | None = None
    male: bool | None = None
    motif: str | None = None
    description: str | None
    designer_id: PositiveInt | None = None


class MedarotPaginatedList(BaseModel):
    medarots: list[MedarotRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
