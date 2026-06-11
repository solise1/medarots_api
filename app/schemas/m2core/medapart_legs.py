from pydantic import BaseModel, Field

from app.schemas.medapart import MedapartBase as GeneralMedapartBase


class _M2CoreLegsBase(BaseModel):
    # General Part fields
    part_number: str = Field(examples=["BAT-14"])
    armor: int = Field(examples=[25])

    # Leg specific Fields
    armor: int = Field(examples=[67])
    evasion: int = Field(examples=[48])
    defense: int = Field(examples=[10])
    proximity: int = Field(examples=[39])
    remoteness: int = Field(examples=[16])

    # General FK
    attribute_id: int
    medarot_id: int

    # Leg specific FK
    leg_type_id: int


class M2CoreLegsRead(_M2CoreLegsBase):
    id: int
    medapart_id: int


class M2CoreLegsDetail(_M2CoreLegsBase, GeneralMedapartBase):
    id: int


class _M2CoreLegsCreateFromMedapartId(_M2CoreLegsBase):
    medapart_id: int


class _M2CoreLegsCreateFromName(_M2CoreLegsBase):
    name: str = Field(examples=["Elect-Missile"])


M2CoreLegsCreate = _M2CoreLegsCreateFromMedapartId | _M2CoreLegsCreateFromName


class M2CoreLegsUpdate(_M2CoreLegsBase):
    part_number: str | None = None
    armor: int | None = None

    propulsion: int | None = None
    evasion: int | None = None
    defense: int | None = None
    proximity: int | None = None
    remoteness: int | None = None

    attribute_id: int | None = None
    medarot_id: int | None = None
    medapart_id: int | None = None

    leg_type_id: int | None = None
