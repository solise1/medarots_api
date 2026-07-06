from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    NonNegativeInt,
    PositiveInt,
    model_validator,
)

from app.schemas.medapart import MedapartRead


class _M2CoreHeadBase(BaseModel):
    # General Part fields
    ingame_name: str = Field(title="Official English name", examples=["Psycho Missile"])
    part_number: str = Field(examples=["BAT-11"])
    armor: int = Field(examples=[35])

    # General Weapon fields
    power: int = Field(examples=[8])
    pierce: bool
    success: int = Field(examples=[21])

    # Head field
    uses: int = Field(examples=[8])

    # General FK
    m2core_attribute_id: PositiveInt
    m2core_medarot_id: PositiveInt

    # Weapon specific FK
    m2core_skill_id: PositiveInt
    m2core_action_id: PositiveInt


class M2CoreHeadRead(_M2CoreHeadBase):
    model_config = ConfigDict(from_attributes=True)

    id: PositiveInt
    medapart_id: PositiveInt


class M2CoreHeadData(_M2CoreHeadBase):
    id: PositiveInt


class M2CoreHeadDetail(BaseModel):
    m2core_head_data: M2CoreHeadData
    general_medapart_data: MedapartRead


class M2CoreHeadCreate(_M2CoreHeadBase):
    medapart_id: PositiveInt | None = None
    name: str | None = Field(examples=["Psycho-Missile"], default=None)
    part_number: str | None = Field(examples=["BAT-11"], default=None)

    @model_validator(mode="after")
    def check_medapart_id_or_name(self):
        if self.medapart_id is None and self.name is None:
            raise ValueError("Either 'medapart_id' or 'name' is required")
        return self


class M2CoreHeadUpdate(_M2CoreHeadBase):
    ingame_name: str | None = None
    part_number: str | None = None
    armor: int | None = None

    power: int | None = None
    pierce: bool | None = None
    success: int | None = None

    uses: int | None = None

    m2core_attribute_id: PositiveInt | None = None
    m2core_skill_id: PositiveInt | None = None
    m2core_action_id: PositiveInt | None = None

    m2core_medarot_id: PositiveInt | None = None
    medapart_id: PositiveInt | None = None


class M2CoreHeadPaginatedList(BaseModel):
    m2core_heads: list[M2CoreHeadRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
