from pydantic import BaseModel, Field

from app.schemas.leg_type import LegTypeBase

# WIP


class LegTypeRead(LegTypeBase):
    """
    Inherits from LegTypeBase because the response will include all info from the base table.
    """

    id: int
    description: str = Field(
        examples=['Best when battling in "Plains" & "Desert" fields.']
    )


class LegTypeCreateBase(BaseModel):
    description: str
    leg_type_id: int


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
