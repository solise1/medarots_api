from sqlmodel import Field

from .base_table import Base


class Action(Base, table=True):
    """
    Actions refer to the type of action Medaparts do,
    such as shooting, striking, defending, etc.
    """

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    english: str = Field(index=True)
    japanese: str = Field(index=True)
    description: str
    # Missing kind (ex: Shoot, Aim Shot, etc)
