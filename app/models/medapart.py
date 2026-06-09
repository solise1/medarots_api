from pydantic import BaseModel, ConfigDict
from sqlmodel import Field, SQLModel

from .examples import example_medapart_data


class Medapart(SQLModel, table=True):
    """
    Contains data shared by Medaparts across different games and the Anime.
    """

    id: int | None = Field(default=None, primary_key=True)

    name: str = Field(index=True)
    japanese: str = Field(index=True)
    english: str | None = Field(index=True, default=None)
    male: bool | None = None

    medarot_id: int = Field(foreign_key="medarot.id")


class MedapartBase(BaseModel):
    name: str
    japanese: str
    english: str | None
    male: bool
    medarot_id: int


class MedapartRead(MedapartBase):
    id: int


class MedapartCreate(MedapartBase):
    model_config = ConfigDict(json_schema_extra={"examples": [example_medapart_data]})


class MedapartUpdate(MedapartBase):
    name: str | None = None
    japanese: str | None = None
    english: str | None = None
    male: bool | None = None
    medarot_id: int | None = None

    model_config = ConfigDict(json_schema_extra={"examples": [example_medapart_data]})
