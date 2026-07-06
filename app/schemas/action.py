from pydantic import BaseModel, ConfigDict, Field, NonNegativeInt, PositiveInt


class _ActionBase(BaseModel):
    name: str = Field(examples=["Sword"])
    japanese: str = Field(examples=["ソード"])


class ActionRead(_ActionBase):
    model_config = ConfigDict(from_attributes=True)

    id: PositiveInt


class ActionCreate(_ActionBase):
    pass


class ActionUpdate(_ActionBase):
    name: str | None = None
    japanese: str | None = None


class ActionPaginatedList(BaseModel):
    actions: list[ActionRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
