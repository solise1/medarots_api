from sqlmodel import Field, SQLModel


class Medarot(SQLModel, table=True):
    """
    Contains data shared by Medarots across different games and the Anime.
    """

    id: int | None = Field(default=None, primary_key=True)

    name: str = Field(index=True)
    japanese: str = Field(index=True)
    english: str | None = Field(index=True, default=None)

    male: bool = Field(default=True, index=True)
    motif: str
    description: str | None = Field(default=None)

    designer_id: int | None = Field(foreign_key="designer.id", nullable=True)
