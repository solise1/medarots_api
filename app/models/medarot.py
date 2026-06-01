from sqlmodel import Field, SQLModel


class MedarotBase(SQLModel):
    name: str
    english: str
    japanese: str
    gender: str
    motif: str
    model_number: str


# Need to repeat most fields to pass options, also including motif and designer
# because not doing it might be more confusing as the rest of the spec is complete
class Medarot(MedarotBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    english: str = Field(index=True)
    japanese: str = Field(index=True)
    gender: str = Field(default="M", index=True)
    motif: str
    designer: str
    model_number: str = Field(index=True)
    description: str = Field(default="")
    anime_model_number: str | None = Field(default=None)
    game_appearances: str | None = Field(default=None)
    other_appearances: str | None = Field(default=None)


class MedarotList(MedarotBase):
    pass


class MedarotCreate(MedarotBase):
    designer: str
    description: str
    anime_model_number: str
    game_appearances: str
    other_appearances: str


class MedarotUpdate(SQLModel):
    name: str | None = None
    english: str | None = None
    japanese: str | None = None
    gender: str | None = None
    motif: str | None = None
    model_number: str | None = None
    designer: str | None = None
    description: str | None = None
    anime_model_number: str | None = None
    game_appearances: str | None = None
    other_appearances: str | None = None
