from sqlmodel import Field

from app.models.m2core.base_table import Base


class Action(Base, table=True):
    """
    Actions represent attacks and other effects from Medaparts.
    """

    id: int | None = Field(default=None, primary_key=True)

    name: str = Field(index=True)
    english: str = Field(index=True)
    japanese: str = Field(index=True)
