from pydantic import BaseModel, Field

from app.schemas.medapart import MedapartBase as GeneralMedapartBase


class _M2CoreArmBase(BaseModel):
    # General Part fields
    part_number: str = Field(examples=["BAT-12", "BAT-13"])
    armor: int = Field(examples=[30, 30])

    # General Weapon fields
    power: int = Field(examples=[3, 5])
    pierce: bool
    success: int = Field(examples=[28, 14])

    # Arm fields
    charge: int = Field(examples=[14, 18])
    radiation: int = Field(examples=[8, 10])
    left: bool

    # General FK
    attribute_id: int
    medarot_id: int

    # Weapon specific FK
    skill_id: int
    action_id: int


class M2CoreArmRead(_M2CoreArmBase):
    id: int
    medapart_id: int


class M2CoreArmDetail(_M2CoreArmBase, GeneralMedapartBase):
    id: int


class _M2CoreArmCreateFromMedapartId(_M2CoreArmBase):
    medapart_id: int


class _M2CoreArmCreateFromName(_M2CoreArmBase):
    name: str = Field(examples=["Elect-Missile"])


M2CoreArmCreate = _M2CoreArmCreateFromMedapartId | _M2CoreArmCreateFromName


class M2CoreArmUpdate(BaseModel):
    part_number: str | None = None
    armor: int | None = None

    power: int | None = None
    pierce: bool | None = None
    success: int | None = None

    charge: int | None = None
    radiation: int | None = None
    left: bool | None = None

    attribute_id: int | None = None
    medarot_id: int | None = None
    medapart_id: int | None = None

    skill_id: int | None = None
    action_id: int | None = None
