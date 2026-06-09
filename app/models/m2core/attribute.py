from sqlmodel import Field

from .base_table import Base


class Attribute(Base, table=True):
    """
    Every Medapart has an Attribute. Some attributes do
    nothing, but most represent special effects from
    Medaparts, ex: Anti-Air is highly effective against
    Flying-type Medarots, or Missile always hitting the
    target.

    Some Attributes give a passive effect that's always
    active, such as being immune to traps. Most of these
    are passive only, meaning they do nothing in battle.
    """

    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    english: str = Field(index=True)
    japanese: str = Field(index=True)
    effects: str
    passive_effects: str | None = Field(default=None)
    passive_effects_only: bool = Field(default=False)
