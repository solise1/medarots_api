from sqlmodel import Field, SQLModel


class Designer(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    bio: str | None = Field(default=None)
