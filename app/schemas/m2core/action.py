from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    NonNegativeInt,
    PositiveInt,
    model_validator,
)

from app.schemas.action import ActionRead


class _M2CoreActionBase(BaseModel):
    ingame_name: str = Field(title="Official English name", examples=["Scout"])
    active_effect: str | None
    passive_effect: str | None


class M2CoreActionRead(_M2CoreActionBase):
    model_config = ConfigDict(from_attributes=True)

    id: PositiveInt
    action_id: PositiveInt


class M2CoreActionData(_M2CoreActionBase):
    id: PositiveInt


class M2CoreActionDetail(BaseModel):
    m2core_action_data: M2CoreActionData
    general_action_data: ActionRead


class M2CoreActionCreate(_M2CoreActionBase):
    action_id: PositiveInt | None = None
    name: str | None = Field(examples=["Sword"], default=None)

    @model_validator(mode="after")
    def check_action_id_or_name(self):
        if self.action_id is None and self.name is None:
            raise ValueError("Either 'action_id' or 'name' is required")
        return self


class M2CoreActionUpdate(BaseModel):
    ingame_name: str | None = None
    active_effect: str | None = None
    passive_effect: str | None = None

    action_id: PositiveInt | None = None


class M2CoreActionPaginatedList(BaseModel):
    m2core_actions: list[M2CoreActionRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
