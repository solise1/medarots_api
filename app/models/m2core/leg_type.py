from sqlmodel import Field

from app.models.m2core.base_table import Base


class LegType(Base, table=True):
    id: int | None = Field(default=None, primary_key=True)
    description: str
    leg_type_id: int = Field(foreign_key="leg_type.id")
