from sqlmodel import Field, SQLModel


class Medapart(SQLModel, table=True):
    """
    This table contains the data that's shared by Medaparts across different games and the Anime.
    """

    id: int | None = Field(default=None, primary_key=True)

    name: str = Field(index=True)
    japanese: str = Field(index=True)
    english: str | None = Field(index=True, default=None)

    medarot_id: int = Field(foreign_key="medarot.id")


class MedapartBase(SQLModel):
    """
    Not used directly, it's there only to be imported as a base for exposing data.
    """

    name: str
    japanese: str
    english: str | None
