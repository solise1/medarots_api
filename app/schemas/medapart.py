from pydantic import BaseModel, Field, NonNegativeInt, PositiveInt


class MedapartBase(BaseModel):
    name: str = Field(examples=["Elect-Missile"])
    japanese: str = Field(examples=["エレクトミサイル"])
    male: bool
    medarot_id: PositiveInt


class MedapartRead(MedapartBase):
    id: PositiveInt


class MedapartCreate(MedapartBase):
    pass


class MedapartUpdate(MedapartBase):
    name: str | None = None
    japanese: str | None = None
    male: bool | None = None
    medarot_id: PositiveInt | None = None


class MedapartPaginatedList(BaseModel):
    medaparts: list[MedapartRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
