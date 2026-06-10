from pydantic import BaseModel, ConfigDict
from sqlmodel import Field

from app.models.m2core.base_table import Base
from app.models.medarot import MedarotBase


class Medarot(Base, table=True):
    model_number: str = Field(primary_key=True)
    medarot_id: int | None = Field(foreign_key="medarot.id", nullable=False)


class M2CoreMedarotRead(MedarotBase):
    """
    Inherits from MedarotBase because the response will include all info from the base table.
    """

    model_number: str


class _M2CoreMedarotCreateBase(BaseModel):
    model_number: str


class _M2CoreMedarotCreateFromMedarotId(_M2CoreMedarotCreateBase):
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


class _M2CoreMedarotCreateFromName(_M2CoreMedarotCreateBase):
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


class _M2CoreMedarotCreateFromJapanese(_M2CoreMedarotCreateBase):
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


class _M2CoreMedarotCreateFromEnglish(_M2CoreMedarotCreateBase):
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


M2CoreMedarotCreate = (
    _M2CoreMedarotCreateFromMedarotId
    | _M2CoreMedarotCreateFromName
    | _M2CoreMedarotCreateFromJapanese
    | _M2CoreMedarotCreateFromEnglish
)


class M2CoreMedarotUpdate(BaseModel):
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
