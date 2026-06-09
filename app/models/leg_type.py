from pydantic import BaseModel, ConfigDict
from sqlmodel import Field, SQLModel

from .examples import example_leg_type_data


class LegType(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    english: str = Field(index=True)
    japanese: str = Field(index=True)


class LegTypeBase(BaseModel):
    name: str
    english: str
    japanese: str


class LegTypeRead(LegTypeBase):
    id: int


class LegTypeCreate(LegTypeBase):
    model_config = ConfigDict(json_schema_extra={"examples": [example_leg_type_data]})


class LegTypeUpdate(LegTypeBase):
    name: str | None = None
    japanese: str | None = None
    english: str | None = None

    model_config = ConfigDict(json_schema_extra={"examples": [example_leg_type_data]})
