from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, NonNegativeInt, PositiveInt


class TypeEnum(str, Enum):
    head = "head"
    left_arm = "left_arm"
    right_arm = "right_arm"
    legs = "legs"


class _MedapartBase(BaseModel):
    name: str = Field(examples=["Elect-Missile"])
    japanese: str = Field(examples=["エレクトミサイル"])
    male: bool
    medarot_id: PositiveInt
    type: TypeEnum


class MedapartRead(_MedapartBase):
    model_config = ConfigDict(from_attributes=True)

    id: PositiveInt


class MedapartCreate(_MedapartBase):
    pass


class MedapartUpdate(_MedapartBase):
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
