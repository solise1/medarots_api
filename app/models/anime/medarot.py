from sqlmodel import Field

from .base_table import Base


class Medarot(Base):
    id: int | None = Field(default=None, primary_key=True)
    model_number: str = Field(index=True)
