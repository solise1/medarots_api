from sqlmodel import Field

from app.models.m2core.base_table import Base


class MedapartLegs(Base, table=True):
    id: int | None = Field(default=None, primary_key=True)

    # General Part fields
    part_number: str | None = Field(default=None)
    armor: int

    # Leg specific Fields
    propulsion: int
    evasion: int
    defense: int
    proximity: int
    remoteness: int

    # General FK
    attribute_id: int = Field(foreign_key="m2core_attribute.id")
    medarot_id: int = Field(foreign_key="m2core_medarot.id")
    medapart_id: int = Field(foreign_key="medapart.id")

    # Leg specific FK
    leg_type_id: int = Field(foreign_key="m2core_leg_type.id")
