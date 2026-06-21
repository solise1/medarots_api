from pydantic import BaseModel, Field, NonNegativeInt, PositiveInt


class SkillBase(BaseModel):
    name: str = Field(title="Name", examples=["Strike"])
    japanese: str = Field(examples=["なぐる"])


class SkillRead(SkillBase):
    id: PositiveInt


class SkillCreate(SkillBase):
    pass


class SkillUpdate(SkillBase):
    name: str | None = None
    japanese: str | None = None


class SkillPaginatedList(BaseModel):
    skills: list[SkillRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
