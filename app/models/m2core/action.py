from pydantic import BaseModel, ConfigDict
from sqlmodel import Field

from app.models.m2core.base_table import Base
from app.models.m2core.examples import example_action_data


class Action(Base, table=True):
    """
    All Arms and Heads have an Action, which may or may not add a secondary effect. Secondary
    effects can be active (such as Anti-Air giving a huge boost against Flying Medarots), passive
    (such as CancelBomb, which makes the Medarot immune to Missile or Napalm attacks) or both
    (like Break Form, which can be used actively to remove the opponent's traps and passively
    makes the Medarot immune to Traps).
    """

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    english: str = Field(index=True)
    japanese: str = Field(index=True)
    description: str
    active_effect: str | None = Field(default=None)
    passive_effect: str | None = Field(default=None)


class _M2CoreActionBase(BaseModel):
    name: str
    english: str
    japanese: str
    description: str
    active_effect: str | None
    passive_effect: str | None


class M2CoreActionBaseCreate(_M2CoreActionBase):
    model_config = ConfigDict(json_schema_extra={"examples": [example_action_data]})


class M2CoreActionBaseUpdate(BaseModel):
    name: str | None = None
    english: str | None = None
    japanese: str | None = None

    model_config = ConfigDict(json_schema_extra={"examples": [example_action_data]})
