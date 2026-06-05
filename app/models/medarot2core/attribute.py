from sqlmodel import Field

from .base import Base


class Attribute(Base, table=True):
    id: int | None = Field(default=None, primary_key=True)
    english: str = Field(index=True)
    japanese: str = Field(index=True)
    description: str
    # TODO: check what else to map here
