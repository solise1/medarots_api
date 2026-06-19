from pydantic import BaseModel, Field, model_validator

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
    m2core_medarot_id: int

    # Weapon specific FK
    m2core_skill_id: int
    m2core_action_id: int


class M2CoreHeadRead(_M2CoreHeadBase):
    id: int
    medapart_id: int


class M2CoreHeadDetail(BaseModel):
    m2core_head_data: M2CoreHeadRead
    general_medapart_data: GeneralMedapartBase


class M2CoreHeadCreate(_M2CoreHeadBase):
    medapart_id: int | None = None
    name: str | None = Field(examples=["Psycho-Missile"], default=None)
    part_number: str | None = Field(examples=["BAT-11"], default=None)

    @model_validator(mode="after")
    def check_medapart_id_or_name(self):
        if self.medapart_id is None and self.name is None:
            raise ValueError("Either 'medapart_id' or 'name' is required")
        return self


class M2CoreHeadUpdate(_M2CoreHeadBase):
    part_number: str | None = None

    armor: int | None = None
    power: int | None = None
    pierce: bool | None = None
    success: int | None = None

    uses: int | None = None

    attribute_id: int | None = None
    m2core_skill_id: int | None = None
    m2core_action_id: int | None = None

    m2core_medarot_id: int | None = None
    medapart_id: int | None = None


class M2CoreHeadPaginatedList(BaseModel):
    m2core_heads: list[M2CoreHeadRead]
    total: int
    offset: int
    limit: int
    has_more: bool
