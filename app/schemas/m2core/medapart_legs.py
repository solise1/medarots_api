from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    NonNegativeInt,
    PositiveInt,
    model_validator,
)

from app.schemas.medapart import MedapartRead


class _M2CoreLegsBase(BaseModel):
    # General Part fields
    ingame_name: str = Field(title="Official English name", examples=["Grave"])
    part_number: str = Field(examples=["BAT-14"])
    armor: int = Field(examples=[25])

    # Leg specific Fields
    propulsion: int = Field(examples=[67])
    evasion: int = Field(examples=[48])
    defense: int = Field(examples=[10])
    proximity: int = Field(examples=[39])
    remoteness: int = Field(examples=[16])

    # General FK
    m2core_attribute_id: PositiveInt
    m2core_medarot_id: PositiveInt

    # Leg specific FK
    m2core_leg_type_id: PositiveInt


class M2CoreLegsRead(_M2CoreLegsBase):
    model_config = ConfigDict(from_attributes=True)

    id: PositiveInt
    medapart_id: PositiveInt


class M2CoreLegsData(_M2CoreLegsBase):
    id: PositiveInt


class M2CoreLegsDetail(BaseModel):
    m2core_legs_data: M2CoreLegsData
    general_medapart_data: MedapartRead


class M2CoreLegsCreate(_M2CoreLegsBase):
    medapart_id: PositiveInt | None = None
    name: str | None = Field(examples=["Grave"], default=None)
    part_number: str | None = Field(examples=["BAT-14"], default=None)

    @model_validator(mode="after")
    def check_medapart_id_or_name(self):
        if self.medapart_id is None and self.name is None:
            raise ValueError("Either 'medapart_id' or 'name' is required")
        return self


class M2CoreLegsUpdate(_M2CoreLegsBase):
    ingame_name: str | None = None
    part_number: str | None = None
    armor: int | None = None

    propulsion: int | None = None
    evasion: int | None = None
    defense: int | None = None
    proximity: int | None = None
    remoteness: int | None = None

    m2core_attribute_id: PositiveInt | None = None
    m2core_medarot_id: PositiveInt | None = None
    medapart_id: PositiveInt | None = None

    m2core_leg_type_id: PositiveInt | None = None


class M2CoreLegsPaginatedList(BaseModel):
    m2core_legs: list[M2CoreLegsRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
