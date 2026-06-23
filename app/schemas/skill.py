from pydantic import BaseModel, ConfigDict, Field, NonNegativeInt, PositiveInt


class _SkillBase(BaseModel):
    name: str = Field(title="Name", examples=["Strike"])
    japanese: str = Field(examples=["なぐる"])


class SkillRead(_SkillBase):
    model_config = ConfigDict(from_attributes=True)

    id: PositiveInt


class SkillCreate(_SkillBase):
    pass


class SkillUpdate(_SkillBase):
    name: str | None = None
    japanese: str | None = None


class SkillPaginatedList(BaseModel):
    skills: list[SkillRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
