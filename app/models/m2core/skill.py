from sqlmodel import Field

from .base_table import Base


class Skill(Base, table=True):
    """
    Skills refer to the stat the Medapart uses to do an action, such as shooting,
    striking, defending, etc.
    """

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    english: str = Field(index=True)
    japanese: str = Field(index=True)
    description: str
