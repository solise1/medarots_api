from sqlmodel import Field, SQLModel


class Medarot(SQLModel, table=True):
    """
    This table contains the data that's shared by Medarots across different games and the Anime.
    """

    id: int | None = Field(default=None, primary_key=True)

    name: str = Field(index=True)
    japanese: str = Field(index=True)
    english: str | None = Field(index=True, default=None)

    male: bool = Field(default=True, index=True)
    motif: str
    description: str | None = Field(default=None)

    designer_id: int | None = Field(foreign_key="designer.id", nullable=True)


class MedarotBase(SQLModel):
    name: str
    japanese: str
    english: str | None
    male: bool
    motif: str
    description: str | None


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

    model_config = {  # ty:ignore[invalid-assignment]
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Gaufbullet",
                    "japanese": "ゴーフバレット",
                    "english": "Noctobat",
                    "male": True,
                    "motif": "Bat",
                    "description": "Unlike its predeccesor, CoffinBat, Gaufbullet attacks using anti-air missiles. Its arm parts are missile carriers and it has manipulator hands on its legs parts. Aside from that, Gaufbullet is a rather weak Medarot, but if wisely used it can be a threatening anti-air attacker.",
                    "designer_id": 1,
                },
                {"english": "Noctobat", "japanese": "ゴーフバレット"},
            ]
        }
    }
