from sqlmodel import Field, SQLModel


class Designer(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

    name: str
    japanese: str | None = Field(default=None)
    bio: str | None = Field(default=None)
