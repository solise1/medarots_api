from pydantic import BaseModel, ConfigDict
from sqlmodel import Field, SQLModel

from .examples import example_medal_data


class Medal(SQLModel, table=True):
    """
    Contains data shared by Medals across different games and the Anime.
    """

    id: int | None = Field(default=None, primary_key=True)

    name: str = Field(index=True)
    japanese: str = Field(index=True)
    english: str | None = Field(index=True, default=None)


class MedalBase(BaseModel):
    name: str
    japanese: str
    english: str | None


class MedalRead(MedalBase):
    id: int


class MedalCreate(MedalBase):
    model_config = ConfigDict(json_schema_extra={"examples": [example_medal_data]})


class MedalUpdate(MedalBase):
    name: str | None = None
    japanese: str | None = None
    english: str | None = None

    model_config = ConfigDict(json_schema_extra={"examples": [example_medal_data]})
