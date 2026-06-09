from pydantic import BaseModel, ConfigDict
from sqlmodel import Field, SQLModel

from .examples import example_medarot_data


class Medarot(SQLModel, table=True):
    """
    Contains data shared by Medarots across different games and the Anime.
    """

    id: int | None = Field(default=None, primary_key=True)

    name: str = Field(index=True)
    japanese: str = Field(index=True)
    english: str | None = Field(index=True, default=None)

    male: bool = Field(default=True, index=True)
    motif: str
    description: str | None = Field(default=None)

    designer_id: int | None = Field(foreign_key="designer.id", nullable=True)


class MedarotBase(BaseModel):
    name: str
    japanese: str
    english: str | None
    male: bool
    motif: str
    description: str | None
    designer_id: int | None


class MedarotRead(MedarotBase):
    id: int


class MedarotCreate(MedarotBase):
    model_config = ConfigDict(json_schema_extra={"examples": [example_medarot_data]})


class MedarotUpdate(MedarotBase):
    name: str | None = None
    japanese: str | None = None
    english: str | None = None
    male: bool | None = None
    motif: str | None = None
    description: str | None

    designer_id: int | None = None

    model_config = ConfigDict(json_schema_extra={"examples": [example_medarot_data]})
