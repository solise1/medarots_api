from sqlmodel import Field

from app.models.medapart import MedapartBase

from .base_table import Base


class Medapart(Base):
    id: int | None = Field(default=None, primary_key=True)

    part_number: str | None = Field(default=None)
    armor: int

    action_id: int = Field(foreign_key="m2core_action.id")
    attribute_id: int = Field(foreign_key="m2core_attribute.id")
    medarot_id: int = Field(foreign_key="m2core_medarot.id")

    medapart_id: int = Field(foreign_key="medapart.id")


class MedapartWeapon(Medapart):
    skill: str
    success: int
    power: int
    pierce: bool
    action: str  # TODO: extract this into action.py
    # TODO: Add missing Aim field (which represents where an arm or head aims)


class MedapartHead(MedapartWeapon, table=True):
    uses: int


class MedapartArm(MedapartWeapon, table=True):
    charge: int
    radiation: int
    left: bool


class MedapartLegs(Medapart, table=True):
    propulsion: int
    evasion: int
    defense: int
    proximity: int
    remoteness: int
    leg_type: str

class MedapartRead(MedapartBase):
