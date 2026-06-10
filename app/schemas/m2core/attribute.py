from pydantic import BaseModel, ConfigDict
from sqlmodel import Field

from app.models.m2core.base_table import Base
from app.models.m2core.examples import example_attribute_data


class Attribute(Base, table=True):
    """
    Every Medapart a most Medals have an Attribute. When the Attribute from a Medapart matches the
    Attribute of the Medal it gets a compatibility bonus.
    """

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    english: str = Field(index=True)
    japanese: str = Field(index=True)


class _M2CoreAttributeBase(BaseModel):
    name: str
    english: str
    japanese: str


class M2CoreAttributeBaseCreate(_M2CoreAttributeBase):
    model_config = ConfigDict(json_schema_extra={"examples": [example_attribute_data]})


class M2CoreAttributeBaseUpdate(BaseModel):
    name: str | None = None
    english: str | None = None
    japanese: str | None = None

    model_config = ConfigDict(json_schema_extra={"examples": [example_attribute_data]})
