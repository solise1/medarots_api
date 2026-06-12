from pydantic import BaseModel, Field


class ActionBase(BaseModel):
    name: str = Field(examples=["Sword"])
    japanese: str = Field(examples=["ソード"])
    english: str = Field(
        title="Official English translation",
        examples=["Sword"],
    )


class M2CoreActionRead(ActionBase):
    id: int


class M2CoreActionCreate(ActionBase):
    pass


class M2CoreActionUpdate(ActionBase):
    name: str | None = None
    japanese: str | None = None
    english: str | None = None
