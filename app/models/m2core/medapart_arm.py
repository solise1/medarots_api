from sqlmodel import Field

from app.models.m2core.base_table import Base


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
