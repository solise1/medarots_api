from sqlmodel import Field, SQLModel

from app.models.medarot import MedarotBase


class Medarot(SQLModel, table=True):
    model_number: str = Field(primary_key=True)
    medarot_id: int | None = Field(foreign_key="medarot.id", nullable=False)


class MedarotRead(MedarotBase):
    model_number: str


class MedarotCreateBase(SQLModel):
    model_number: str


class MedarotCreateFromMedarotId(MedarotCreateBase):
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


class MedarotCreateFromName(MedarotCreateBase):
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


class MedarotCreateFromJapanese(MedarotCreateBase):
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


class MedarotCreateFromEnglish(MedarotCreateBase):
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
