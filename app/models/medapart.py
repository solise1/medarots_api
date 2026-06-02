from pydantic.alias_generators import to_snake
from sqlalchemy.orm import declared_attr
from sqlmodel import Field, SQLModel

# Implements snake_case
class SQLModelBase(SQLModel):
    @declared_attr.directive
    @classmethod
    def __tablename__(cls) -> str: # type: ignore
        return to_snake(cls.__name__)


class MedapartBase(SQLModelBase):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    english: str = Field(index=True)
    japanese: str = Field(index=True)
    gender: str = Field(default="M", index=True)
    part_number: str | None = Field(default=None)
    attribute: str  = Field(index=True)
    armor: int

    medarot_id: int = Field(foreign_key="medarot.id")


class MedapartWeapon(MedapartBase):
    skill: str
    success: int
    power: int
    pierce: bool
    action: str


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
