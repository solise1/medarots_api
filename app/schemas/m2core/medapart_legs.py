from pydantic import BaseModel, Field, model_validator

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
    m2core_medarot_id: int

    # Leg specific FK
    m2core_leg_type_id: int


class M2CoreLegsRead(_M2CoreLegsBase):
    id: int
    medapart_id: int


class M2CoreLegsDetail(BaseModel):
    m2core_legs_data: M2CoreLegsRead
    general_medapart_data: GeneralMedapartBase


class M2CoreLegsCreate(_M2CoreLegsBase):
    medapart_id: int | None = None
    name: str | None = Field(examples=["Grave"], default=None)
    part_number: str | None = Field(examples=["BAT-14"], default=None)

    @model_validator(mode="after")
    def check_medapart_id_or_name(self):
        if self.medapart_id is None and self.name is None:
            raise ValueError("Either 'medapart_id' or 'name' is required")
        return self


class M2CoreLegsUpdate(_M2CoreLegsBase):
    part_number: str | None = None
    armor: int | None = None

    propulsion: int | None = None
    evasion: int | None = None
    defense: int | None = None
    proximity: int | None = None
    remoteness: int | None = None

    attribute_id: int | None = None
    m2core_medarot_id: int | None = None
    medapart_id: int | None = None

    m2core_leg_type_id: int | None = None


class M2CoreLegsPaginatedList(BaseModel):
    m2core_legs: list[M2CoreLegsRead]
    total: int
    offset: int
    limit: int
    has_more: bool
