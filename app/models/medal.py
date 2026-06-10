from sqlmodel import Field, SQLModel


class Medal(SQLModel, table=True):
    """
    Contains data shared by Medals across different games and the Anime.
    """

    id: int | None = Field(default=None, primary_key=True)

    name: str = Field(index=True)
    japanese: str = Field(index=True)
    english: str | None = Field(index=True, default=None)
