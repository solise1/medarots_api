from pydantic import BaseModel, ConfigDict
from sqlmodel import Field

from app.models.m2core.base_table import Base
from app.models.m2core.examples import example_legs_data
from app.models.medapart import MedapartBase as GeneralMedapartBase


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


class _M2CoreLegsBase(BaseModel):
    part_number: str
    armor: int

    propulsion: int
    evasion: int
    defense: int
    proximity: int
    remoteness: int

    attribute_id: int
    medarot_id: int
    medapart_id: int

    leg_type_id: int


class M2CoreLegsRead(_M2CoreLegsBase, GeneralMedapartBase):
    id: int


class M2CoreLegsCreate(_M2CoreLegsBase):
    model_config = ConfigDict(json_schema_extra={"examples": [example_legs_data]})


class M2CoreLegsUpdate(_M2CoreLegsBase):
    part_number: str | None = None
    armor: int | None = None

    propulsion: int | None = None
    evasion: int | None = None
    defense: int | None = None
    proximity: int | None = None
    remoteness: int | None = None

    attribute_id: int | None = None
    medarot_id: int | None = None
    medapart_id: int | None = None

    leg_type_id: int | None = None

    model_config = ConfigDict(json_schema_extra={"examples": [example_legs_data]})
