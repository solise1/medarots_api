from pydantic import BaseModel, ConfigDict
from sqlmodel import Field

from app.models.leg_type import LegTypeBase
from app.models.m2core.base_table import Base


class LegType(Base, table=True):
    id: int | None = Field(default=None, primary_key=True)
    description: str
    leg_type_id: int = Field(foreign_key="leg_type.id")


class LegTypeRead(LegTypeBase):
    """
    Inherits from LegTypeBase because the response will include all info from the base table.
    """

    id: int
    description: str


class LegTypeCreateBase(BaseModel):
    description: str
    leg_type_id: int

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {
                    "leg_type_id": 1,
                    "description": 'Best when battling in "Plains" & "Desert" fields.',
                }
            ]
        }
    )


class LegTypeUpdateBase(BaseModel):
    description: str | None = None
    leg_type_id: int | None = None

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {
                    "leg_type_id": 1,
                    "description": 'Best when battling in "Plains" & "Desert" fields.',
                }
            ]
        }
    )
