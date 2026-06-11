from sqlmodel import Field, SQLModel


class LegType(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

    name: str = Field(index=True)
    english: str = Field(index=True)
    japanese: str = Field(index=True)
