from sqlmodel import Field, SQLModel


class Skill(SQLModel, table=True):
    """
    Skills refer to the stat the Medapart uses to do an action.
    """

    id: int | None = Field(default=None, primary_key=True)

    name: str = Field(index=True)
    english: str = Field(index=True)
    japanese: str = Field(index=True)
