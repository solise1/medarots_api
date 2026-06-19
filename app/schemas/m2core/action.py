from pydantic import BaseModel, Field, model_validator

from app.schemas.action import ActionBase


class _M2CoreActionBase(BaseModel):
    description: str = Field(examples=["Physical attack with no added effects."])
    active_effect: str | None
    passive_effect: str | None


class M2CoreActionRead(_M2CoreActionBase):
    id: int
    action_id: int


class M2CoreActionDetail(BaseModel):
    m2core_action_data: M2CoreActionRead
    general_action_data: ActionBase


class M2CoreActionCreate(_M2CoreActionBase):
    action_id: int | None = None
    name: str | None = Field(examples=["Sword"], default=None)

    @model_validator(mode="after")
    def check_action_id_or_name(self):
        if self.action_id is None and self.name is None:
            raise ValueError("Either 'action_id' or 'name' is required")
        return self


class M2CoreActionUpdate(BaseModel):
    description: str | None = None
    active_effect: str | None = None
    passive_effect: str | None = None

    action_id: int | None = None


class M2CoreActionPaginatedList(BaseModel):
    m2core_actions: list[M2CoreActionRead]
    total: int
    offset: int
    limit: int
    has_more: bool
