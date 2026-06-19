from pydantic import BaseModel, Field, PositiveInt


class ActionBase(BaseModel):
    name: str = Field(examples=["Sword"])
    japanese: str = Field(examples=["ソード"])
    english: str = Field(
        title="Official English translation",
        examples=["Sword"],
    )


class ActionRead(ActionBase):
    id: PositiveInt


class ActionCreate(ActionBase):
    pass


class ActionUpdate(ActionBase):
    name: str | None = None
    japanese: str | None = None
    english: str | None = None


class ActionPaginatedList(BaseModel):
    actions: list[ActionRead]
    total: int
    offset: int
    limit: int
    has_more: bool
