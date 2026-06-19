from pydantic import BaseModel, Field, model_validator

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
    m2core_medarot_id: int

    # Weapon specific FK
    m2core_skill_id: int
    m2core_action_id: int


class M2CoreArmRead(_M2CoreArmBase):
    id: int
    medapart_id: int


class M2CoreArmDetail(BaseModel):
    m2core_arm_data: M2CoreArmRead
    general_medapart_data: GeneralMedapartBase


class M2CoreArmCreate(_M2CoreArmBase):
    medapart_id: int | None = None
    name: str | None = Field(examples=["Elect-Missile", "Magne-Missile"], default=None)
    part_number: str | None = Field(examples=["BAT-12", "BAT-13"], default=None)

    @model_validator(mode="after")
    def check_medapart_id_or_name(self):
        if self.medapart_id is None and self.name is None:
            raise ValueError("Either 'medapart_id' or 'name' is required")
        return self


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
    m2core_medarot_id: int | None = None
    medapart_id: int | None = None

    m2core_skill_id: int | None = None
    m2core_action_id: int | None = None


class M2CoreArmPaginatedList(BaseModel):
    m2core_arms: list[M2CoreArmRead]
    total: int
    offset: int
    limit: int
    has_more: bool
