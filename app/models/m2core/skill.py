from pydantic import BaseModel, ConfigDict
from sqlmodel import Field

from app.models.m2core.base_table import Base
from app.models.m2core.examples import example_skill_data


class Skill(Base, table=True):
    """
    Skills refer to the stat the Medapart uses to do an action, such as shooting,
    striking, defending, etc. Every skill uses either Proximity or Remoteness, this
    is conveyed through the proximity boolean.
    """

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    english: str = Field(index=True)
    japanese: str = Field(index=True)
    description: str
    proximity: bool
    attack: bool


class _M2CoreSkillBase(BaseModel):
    name: str
    english: str
    japanese: str
    description: str
    proximity: bool
    attack: bool


class M2CoreSkillBaseCreate(_M2CoreSkillBase):
    model_config = ConfigDict(json_schema_extra={"examples": [example_skill_data]})


class M2CoreSkillBaseUpdate(BaseModel):
    name: str | None = None
    english: str | None = None
    japanese: str | None = None
    description: str | None = None
    proximity: bool | None = None
    attack: bool | None = None

    model_config = ConfigDict(json_schema_extra={"examples": [example_skill_data]})
