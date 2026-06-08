from sqlmodel import Field, SQLModel

from app.models.medarot import MedarotBase


class Medarot(SQLModel, table=True):
    model_number: str = Field(primary_key=True)
    medarot_id: int | None = Field(foreign_key="medarot.id", nullable=False)


class MedarotRead(MedarotBase):
    model_number: str

    model_config = {  # ty:ignore[invalid-assignment]
        "json_schema_extra": {
            "examples": [
                {
                    "model_number": "BAT-1",
                    "male": True,
                    "name": "Gaufbullet",
                    "japanese": "ゴーフバレット",
                    "english": "Noctobat",
                    "motif": "Bat",
                    "description": "Unlike its predeccesor, CoffinBat, Gaufbullet attacks using anti-air missiles. Its arm parts are missile carriers and it has manipulator hands on its legs parts. Aside from that, Gaufbullet is a rather weak Medarot, but if wisely used it can be a threatening anti-air attacker.",
                }
            ]
        }
    }


class MedarotCreateFromMedarotId(SQLModel):
    model_number: str
    medarot_id: int

    model_config = {  # ty:ignore[invalid-assignment]
        "json_schema_extra": {
            "examples": [
                {
                    "model_number": "BAT-1",
                    "medarot_id": 1,
                },
            ]
        }
    }


class MedarotCreateFromName(SQLModel):
    model_number: str
    name: str

    model_config = {  # ty:ignore[invalid-assignment]
        "json_schema_extra": {
            "examples": [
                {
                    "model_number": "BAT-1",
                    "name": "Gaufbullet",
                },
            ]
        }
    }


class MedarotCreateFromJapanese(SQLModel):
    model_number: str
    japanese: str

    model_config = {  # ty:ignore[invalid-assignment]
        "json_schema_extra": {
            "examples": [
                {
                    "model_number": "BAT-1",
                    "japanese": "ゴーフバレット",
                },
            ]
        }
    }


class MedarotCreateFromEnglish(SQLModel):
    model_number: str
    english: str

    model_config = {  # ty:ignore[invalid-assignment]
        "json_schema_extra": {
            "examples": [
                {
                    "model_number": "BAT-1",
                    "english": "Noctobat",
                },
            ]
        }
    }


MedarotCreate = (
    MedarotCreateFromMedarotId
    | MedarotCreateFromName
    | MedarotCreateFromJapanese
    | MedarotCreateFromEnglish
)


class MedarotUpdate(SQLModel):
    model_number: str

    model_config = {  # ty:ignore[invalid-assignment]
        "json_schema_extra": {
            "examples": [
                {
                    "model_number": "BAT-1",
                },
            ]
        }
    }
