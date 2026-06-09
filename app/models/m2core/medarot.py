from pydantic import BaseModel, ConfigDict
from sqlmodel import Field, SQLModel

from app.models.medarot import MedarotBase


class Medarot(SQLModel, table=True):
    model_number: str = Field(primary_key=True)
    medarot_id: int | None = Field(foreign_key="medarot.id", nullable=False)


class MedarotRead(MedarotBase):
    """
    Inherits from MedarotBase because the response will include all info from the base table.
    """

    model_number: str


class MedarotCreateBase(BaseModel):
    model_number: str


class MedarotCreateFromMedarotId(MedarotCreateBase):
    medarot_id: int

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {
                    "model_number": "BAT-1",
                    "medarot_id": 1,
                },
            ]
        }
    )


class MedarotCreateFromName(MedarotCreateBase):
    name: str

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {
                    "model_number": "BAT-1",
                    "name": "Gaufbullet",
                },
            ]
        }
    )


class MedarotCreateFromJapanese(MedarotCreateBase):
    japanese: str

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {
                    "model_number": "BAT-1",
                    "japanese": "ゴーフバレット",
                },
            ]
        }
    )


class MedarotCreateFromEnglish(MedarotCreateBase):
    english: str

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {
                    "model_number": "BAT-1",
                    "english": "Noctobat",
                },
            ]
        }
    )


MedarotCreate = (
    MedarotCreateFromMedarotId
    | MedarotCreateFromName
    | MedarotCreateFromJapanese
    | MedarotCreateFromEnglish
)


class MedarotUpdate(BaseModel):
    model_number: str

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {
                    "model_number": "BAT-1",
                },
            ]
        }
    )
