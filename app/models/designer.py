from pydantic import BaseModel, ConfigDict
from sqlmodel import Field, SQLModel

from .examples import example_designer_data


class Designer(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    japanese: str | None = Field(default=None)
    bio: str | None = Field(default=None)


class DesignerBase(BaseModel):
    name: str
    japanese: str
    bio: str | None


class DesignerRead(DesignerBase):
    id: int


class DesignerCreate(DesignerBase):
    model_config = ConfigDict(json_schema_extra={"examples": [example_designer_data]})


class DesignerUpdate(DesignerBase):
    name: str | None = None
    japanese: str | None = None
    bio: str | None = None

    model_config = ConfigDict(json_schema_extra={"examples": [example_designer_data]})
