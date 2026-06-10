from pydantic import BaseModel, ConfigDict
from sqlmodel import Field

from app.models.m2core.base_table import Base
from app.models.m2core.examples import example_left_arm_data, example_right_arm_data
from app.models.medapart import MedapartBase as GeneralMedapartBase


class MedapartArm(Base, table=True):
    id: int | None = Field(default=None, primary_key=True)

    # General Part fields
    part_number: str
    armor: int

    # General Weapon fields
    power: int
    pierce: bool
    success: int

    # Arm fields
    charge: int
    radiation: int
    left: bool

    # General FK
    attribute_id: int = Field(foreign_key="m2core_attribute.id")
    medarot_id: int = Field(foreign_key="m2core_medarot.id")
    medapart_id: int = Field(foreign_key="medapart.id")

    # Weapon specific FK
    skill_id: int = Field(foreign_key="m2core_skill.id")
    action_id: int = Field(foreign_key="m2core_action.id")


class _M2CoreArm(BaseModel):
    part_number: str
    armor: int

    power: int
    pierce: bool
    success: int

    charge: int
    radiation: int
    left: bool

    attribute_id: int
    medarot_id: int
    medapart_id: int

    skill_id: int
    action_id: int


class M2CoreArmRead(_M2CoreArm, GeneralMedapartBase):
    id: int = Field(default=None, primary_key=True)


class M2CoreArmCreate(_M2CoreArm):
    model_config = ConfigDict(
        json_schema_extra={"examples": [example_left_arm_data, example_right_arm_data]}
    )


class M2CoreArmUpdate(_M2CoreArm):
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

    model_config = ConfigDict(
        json_schema_extra={"examples": [example_left_arm_data, example_right_arm_data]}
    )
