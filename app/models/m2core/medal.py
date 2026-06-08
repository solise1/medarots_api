from sqlmodel import Field

from .base_table import Base


class Medal(Base, table=True):
    id: int | None = Field(default=None, primary_key=True)
    # TODO: add starting stats and check what else to map here
    # Will probably need a json to store starting stats for Nae's medals (as they
    # can be picked up at multiple points in the game and that determines the stats)
