from sqlmodel import Field

from .base_table import Base


class Medapart(Base):
    id: int | None = Field(default=None, primary_key=True)

    part_number: str | None = Field(default=None)
    armor: int

    attribute_id: int = Field(foreign_key="m2core_attribute.id")
    medarot_id: int = Field(foreign_key="m2core_medarot.id")

    medapart_id: int = Field(foreign_key="medapart.id")


class MedapartWeapon(Medapart):
    success: int
    power: int
    pierce: bool
    # Remember to make just one call to actions with both action_id and aim_id
    action_id: int = Field(foreign_key="m2core_action.id")
    aim_id: int = Field(foreign_key="m2core_action.id")
