from sqlmodel import Field, SQLModel


class Medapart(SQLModel, table=True):
    """
    Contains data shared by Medaparts across different games and the Anime.
    """

    id: int | None = Field(default=None, primary_key=True)

    name: str = Field(index=True)
    japanese: str = Field(index=True)
    english: str | None = Field(index=True, default=None)
    male: bool | None = None

    medarot_id: int = Field(foreign_key="medarot.id")
