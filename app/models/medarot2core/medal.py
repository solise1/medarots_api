from sqlmodel import Field

from .base import Base


class Medal(Base, table=True):
    id: int | None = Field(default=None, primary_key=True)
    english: str = Field(index=True)
    japanese: str = Field(index=True)
    description: str
    # TODO: add starting stats and check what else to map here
    # Will probably need a json to store starting stats for Nae's medals (as they
    # can be picked up at multiple points in the game and that determines the stats)
