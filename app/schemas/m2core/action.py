from pydantic import BaseModel, Field

from app.schemas.action import ActionBase


class _M2CoreActionBase(BaseModel):
    description: str = Field(examples=["Physical attack with no added effects."])
    active_effect: str | None
    passive_effect: str | None


class M2CoreActionRead(_M2CoreActionBase):
    id: int
    action_id: int


class M2CoreActionDetail(_M2CoreActionBase, ActionBase):
    id: int


class _M2CoreActionCreateFromActionId(_M2CoreActionBase):
    action_id: int


class _M2CoreActionCreateFromName(_M2CoreActionBase):
    name: str = Field(examples=["Sword"])


M2CoreActionCreate = _M2CoreActionCreateFromActionId | _M2CoreActionCreateFromName


class M2CoreActionUpdate(BaseModel):
    description: str | None = None
    active_effect: str | None = None
    passive_effect: str | None = None

    action_id: int | None = None
