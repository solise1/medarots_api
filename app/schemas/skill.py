from pydantic import BaseModel, Field


class SkillBase(BaseModel):
    name: str = Field(title="Name", examples=["Strike"])
    english: str = Field(title="Official English translation", examples=["Strike"])
    japanese: str = Field(examples=["なぐる"])


class SkillRead(SkillBase):
    id: int


class SkillCreate(SkillBase):
    pass


class SkillUpdate(SkillBase):
    name: str | None = None
    japanese: str | None = None
    english: str | None = None


class SkillPaginatedList(BaseModel):
    actions: list[SkillRead]
    total: int
    offset: int
    limit: int
    has_more: bool
