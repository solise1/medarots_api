from sqlmodel import Field, SQLModel


class MedarotBase(SQLModel):
    name: str
    english: str
    japanese: str
    gender: str
    motif: str
    model_number: str


# Need to repeat most fields to pass options, also including motif and designer
# because not doing it might be more confusing as the rest of the spec is complete
class Medarot(MedarotBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    english: str = Field(index=True)
    japanese: str = Field(index=True)
    gender: str = Field(default="M", index=True)
    motif: str
    designer: str
    model_number: str = Field(index=True)
    description: str = Field(default="")
    anime_model_number: str | None = Field(default=None)
    game_appearances: str | None = Field(default=None)
    other_appearances: str | None = Field(default=None)


class MedarotList(MedarotBase):
    model_config = {  # ty:ignore[invalid-assignment]
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Gaufbullet",
                    "english": "Noctobat",
                    "japanese": "ゴーフバレット",
                    "gender": "M",
                    "motif": "Bat",
                    "model_number": "BAT-1",
                }
            ]
        }
    }


class MedarotCreate(MedarotBase):
    designer: str
    description: str
    anime_model_number: str
    game_appearances: str
    other_appearances: str

    model_config = {  # ty:ignore[invalid-assignment]
        "json_schema_extra": {
            "examples": [
                {
                    "english": "Noctobat",
                    "description": "Unlike its predeccesor, CoffinBat, Gaufbullet attacks using anti-air missiles. Its arm parts are missile carriers and it has manipulator hands on its legs parts. Aside from that, Gaufbullet is a rather weak Medarot, but if wisely used it can be a threatening anti-air attacker.",
                    "name": "Gaufbullet",
                    "japanese": "ゴーフバレット",
                    "gender": "M",
                    "model_number": "BAT-1",
                    "motif": "Bat",
                    "designer": "Rin Horuma",
                    "game_appearances": "Medarot 2, Medarot R, Medarot 4, Metabee Shot, Medarot 2 Core, Medarot DS, Medarot 7,  Medarot Dual, Medarot 8, Medarot 9, Medarot Girls Mission, Medarot S",
                    "other_appearances": "Medarot (anime), Medarot Damashii,  Medarot 2 (manga), Medarot OCG,  Medarot DS promo cards",
                    "anime_model_number": "BAT-2120",
                    "rpg_model_number": "BAT-1"
                }
            ]
        }
    }


class MedarotUpdate(SQLModel):
    name: str | None = None
    english: str | None = None
    japanese: str | None = None
    gender: str | None = None
    motif: str | None = None
    model_number: str | None = None
    designer: str | None = None
    description: str | None = None
    anime_model_number: str | None = None
    game_appearances: str | None = None
    other_appearances: str | None = None

    model_config = {  # ty:ignore[invalid-assignment]
        "json_schema_extra": {
            "examples": [
                {
                    "english": "Noctobat",
                    "description": "Unlike its predeccesor, CoffinBat, Gaufbullet attacks using anti-air missiles. Its arm parts are missile carriers and it has manipulator hands on its legs parts. Aside from that, Gaufbullet is a rather weak Medarot, but if wisely used it can be a threatening anti-air attacker.",
                    "name": "Gaufbullet",
                    "japanese": "ゴーフバレット",
                    "gender": "M",
                    "model_number": "BAT-1",
                    "motif": "Bat",
                    "designer": "Rin Horuma",
                    "game_appearances": "Medarot 2, Medarot R, Medarot 4, Metabee Shot, Medarot 2 Core, Medarot DS, Medarot 7,  Medarot Dual, Medarot 8, Medarot 9, Medarot Girls Mission, Medarot S",
                    "other_appearances": "Medarot (anime), Medarot Damashii,  Medarot 2 (manga), Medarot OCG,  Medarot DS promo cards",
                    "anime_model_number": "BAT-2120",
                    "rpg_model_number": "BAT-1"
                },
                {
                    "english": "Noctobat",
                    "japanese": "ゴーフバレット"
                }
            ]
        }
    }
