from pydantic import BaseModel, ConfigDict
from sqlmodel import Field

from app.models.medapart import MedapartBase as GeneralMedapartBase

from .examples import example_head_data
from .medapart_common import MedapartWeapon


class MedapartHead(MedapartWeapon, table=True):
    uses: int


class Medapart2CoreBase(BaseModel):
    part_number: str
    armor: int
    uses: int
    success: int
    power: int
    pierce: bool

    action_id: int
    skill_id: int
    attribute_id: int

    medarot_2core_id: int
    medapart_id: int


class MedapartRead(Medapart2CoreBase, GeneralMedapartBase):
    id: int | None = Field(default=None, primary_key=True)


class MedapartCreate(Medapart2CoreBase):
    model_config = ConfigDict(json_schema_extra={"examples": [example_head_data]})


class MedapartUpdate(Medapart2CoreBase):
    part_number: str | None = None
    armor: int | None = None
    uses: int | None = None
    success: int | None = None
    power: int | None = None
    pierce: bool | None = None
    action_id: int | None = None
    aim_id: int | None = None
    attribute_id: int | None = None
    medapart_id: int | None = None
    medarot_2core_id: int | None = None

    model_config = ConfigDict(json_schema_extra={"examples": [example_head_data]})
