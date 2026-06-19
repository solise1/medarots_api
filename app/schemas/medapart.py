from pydantic import BaseModel, Field


class MedapartBase(BaseModel):
    name: str = Field(examples=["Elect-Missile"])
    japanese: str = Field(examples=["エレクトミサイル"])
    english: str | None = Field(
        title="Official English translation",
        description="This field is optional because most games haven't been officially translated.",
        examples=["Electo Missile"],
    )
    male: bool
    medarot_id: int


class MedapartRead(MedapartBase):
    id: int


class MedapartCreate(MedapartBase):
    pass


class MedapartUpdate(MedapartBase):
    name: str | None = None
    japanese: str | None = None
    english: str | None = None
    male: bool | None = None
    medarot_id: int | None = None


class MedapartPaginatedList(BaseModel):
    medaparts: list[MedapartRead]
    total: int
    offset: int
    limit: int
    has_more: bool
