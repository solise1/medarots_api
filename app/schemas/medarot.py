from pydantic import BaseModel, Field


class MedarotBase(BaseModel):
    name: str = Field(examples=["Gaufbullet"])
    japanese: str = Field(examples=["ゴーフバレット"])
    english: str | None = Field(
        title="Official English translation",
        description="This field is optional because most games haven't been officially translated.",
        examples=["Noctobat"],
    )
    male: bool
    motif: str = Field(examples=["Bat"])
    description: str | None = Field(
        examples=[
            "Unlike its predeccesor, CoffinBat, Gaufbullet attacks using anti-air missiles. Its arm parts are missile carriers and it has manipulator hands on its legs parts. Aside from that, Gaufbullet is a rather weak Medarot, but if wisely used it can be a threatening anti-air attacker."
        ]
    )

    designer_id: int | None = None


class MedarotRead(MedarotBase):
    id: int


class MedarotCreate(MedarotBase):
    pass


class MedarotUpdate(MedarotBase):
    name: str | None = None
    japanese: str | None = None
    english: str | None = None
    male: bool | None = None
    motif: str | None = None
    description: str | None
    designer_id: int | None = None


class MedarotPaginatedList(BaseModel):
    medarots: list[MedarotRead]
    total: int
    offset: int
    limit: int
    has_more: bool
