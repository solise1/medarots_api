from pydantic import BaseModel, Field, NonNegativeInt, PositiveInt


class ActionBase(BaseModel):
    name: str = Field(examples=["Sword"])
    japanese: str = Field(examples=["ソード"])


class ActionRead(ActionBase):
    id: PositiveInt


class ActionCreate(ActionBase):
    pass


class ActionUpdate(ActionBase):
    name: str | None = None
    japanese: str | None = None


class ActionPaginatedList(BaseModel):
    actions: list[ActionRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
