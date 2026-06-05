from sqlmodel import Field

from .base import Base


class MedapartBase(Base):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    english: str = Field(index=True)
    japanese: str = Field(index=True)
    gender: str = Field(default="M", index=True)
    part_number: str | None = Field(default=None)
    attribute: str = Field(index=True)  # TODO: extract this into attribute.py
    armor: int

    medarot2core_id: int = Field()

    medarot_id: int = Field(foreign_key="medarot.model_number")


class MedapartWeapon(MedapartBase):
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


class MedapartLegs(MedapartBase, table=True):
    propulsion: int
    evasion: int
    defense: int
    proximity: int
    remoteness: int
    leg_type: str
