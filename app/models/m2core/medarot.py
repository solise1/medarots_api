from sqlmodel import Field

from app.models.m2core.base_table import Base


class Medarot(Base, table=True):
    id: int | None = Field(default=None, primary_key=True)
    model_number: str = Field(index=True)
    medarot_id: int = Field(foreign_key="medarot.id", nullable=False)
