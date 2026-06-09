from pydantic import BaseModel, ConfigDict
from sqlmodel import Field

from app.models.medapart import MedapartBase as GeneralMedapartBase

from .examples import example_legs_data
from .medapart_common import Medapart


class MedapartLegs(Medapart, table=True):
    propulsion: int
    evasion: int
    defense: int
    proximity: int
    remoteness: int

    leg_type_id: int = Field(foreign_key="m2core_leg_type.id")


class Medapart2CoreBase(BaseModel):
    part_number: str
    armor: int
    propulsion: int
    evasion: int
    defense: int
    proximity: int
    remoteness: int

    leg_type_id: int
    attribute_id: int

    medarot_2core_id: int
    medapart_id: int


class MedapartRead(Medapart2CoreBase, GeneralMedapartBase):
    id: int | None = Field(default=None, primary_key=True)


class MedapartCreate(Medapart2CoreBase):
    model_config = ConfigDict(json_schema_extra={"examples": [example_legs_data]})


class MedapartUpdate(Medapart2CoreBase):
    part_number: str | None = None
    armor: int | None = None
    propulsion: int | None = None
    evasion: int | None = None
    defense: int | None = None
    proximity: int | None = None
    remoteness: int | None = None
    leg_type_id: int | None = None
    attribute_id: int | None = None
    medarot_2core_id: int | None = None
    medapart_id: int | None = None

    model_config = ConfigDict(json_schema_extra={"examples": [example_legs_data]})
