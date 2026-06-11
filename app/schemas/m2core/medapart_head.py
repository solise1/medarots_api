from pydantic import BaseModel, Field

from app.schemas.medapart import MedapartBase as GeneralMedapartBase


class _M2CoreHeadBase(BaseModel):
    # General Part fields
    part_number: str = Field(examples=["BAT-11"])
    armor: int = Field(examples=[35])

    # General Weapon fields
    power: int = Field(examples=[8])
    pierce: bool
    success: int = Field(examples=[21])

    # Head field
    uses: int = Field(examples=[8])

    # General FK
    attribute_id: int
    medarot_id: int

    # Weapon specific FK
    skill_id: int
    action_id: int


class M2CoreHeadRead(_M2CoreHeadBase):
    id: int
    medapart_id: int


class M2CoreHeadDetail(_M2CoreHeadBase, GeneralMedapartBase):
    id: int


class _M2CoreHeadCreateFromMedapartId(_M2CoreHeadBase):
    medapart_id: int


class _M2CoreHeadCreateFromName(_M2CoreHeadBase):
    name: str = Field(examples=["Elect-Missile"])


M2CoreHeadCreate = _M2CoreHeadCreateFromMedapartId | _M2CoreHeadCreateFromName


class M2CoreHeadUpdate(_M2CoreHeadBase):
    part_number: str | None = None

    armor: int | None = None
    power: int | None = None
    pierce: bool | None = None
    success: int | None = None

    uses: int | None = None

    attribute_id: int | None = None
    skill_id: int | None = None
    action_id: int | None = None

    medarot_id: int | None = None
    medapart_id: int | None = None
