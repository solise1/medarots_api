from sqlmodel import Field

from app.models.m2core.base_table import Base


class Attribute(Base, table=True):
    """
    Every Medapart a most Medals have an Attribute. When the Attribute from a Medapart matches the
    Attribute of the Medal it gets a compatibility bonus.
    """

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    english: str = Field(index=True)
    japanese: str = Field(index=True)
