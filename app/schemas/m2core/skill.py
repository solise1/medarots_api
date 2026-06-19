from pydantic import BaseModel, Field, model_validator

from app.schemas.skill import SkillBase


class _M2CoreSkillBase(BaseModel):
    description: str = Field(
        examples=["User can dodge but can't defend during cooldown"]
    )
    proximity: bool
    attack: bool


class M2CoreSkillRead(_M2CoreSkillBase):
    id: int
    skill_id: int


class M2CoreSkillDetail(BaseModel):
    m2core_skill_data: M2CoreSkillRead
    general_skill_data: SkillBase


class M2CoreSkillCreate(_M2CoreSkillBase):
    skill_id: int | None = None
    name: str | None = Field(examples=["Strike"], default=None)

    @model_validator(mode="after")
    def check_skill_id_or_name(self):
        if self.skill_id is None and self.name is None:
            raise ValueError("Either 'skill_id' or 'name' is required")
        return self


class M2CoreSkillUpdate(_M2CoreSkillBase):
    description: str | None = None
    proximity: bool | None = None
    attack: bool | None = None
    skill_id: int | None = None


class M2CoreSkillPaginatedList(BaseModel):
    m2core_skills: list[M2CoreSkillRead]
    total: int
    offset: int
    limit: int
    has_more: bool
