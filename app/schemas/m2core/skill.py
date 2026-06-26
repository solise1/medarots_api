from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    NonNegativeInt,
    PositiveInt,
    model_validator,
)

from app.schemas.skill import SkillRead


class _M2CoreSkillBase(BaseModel):
    ingame_name: str = Field(title="Official English name", examples=["Strike"])
    description: str = Field(
        examples=["User can dodge but can't defend during cooldown."]
    )
    proximity: bool
    attack: bool


class M2CoreSkillRead(_M2CoreSkillBase):
    model_config = ConfigDict(from_attributes=True)

    id: PositiveInt
    skill_id: PositiveInt


class M2CoreSkillData(_M2CoreSkillBase):
    id: PositiveInt


class M2CoreSkillDetail(BaseModel):
    m2core_skill_data: M2CoreSkillData
    general_skill_data: SkillRead


class M2CoreSkillCreate(_M2CoreSkillBase):
    skill_id: PositiveInt | None = None
    name: str | None = Field(examples=["Strike"], default=None)

    @model_validator(mode="after")
    def check_skill_id_or_name(self):
        if self.skill_id is None and self.name is None:
            raise ValueError("Either 'skill_id' or 'name' is required")
        return self


class M2CoreSkillUpdate(_M2CoreSkillBase):
    ingame_name: str | None = None
    description: str | None = None
    proximity: bool | None = None
    attack: bool | None = None
    skill_id: PositiveInt | None = None


class M2CoreSkillPaginatedList(BaseModel):
    m2core_skills: list[M2CoreSkillRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
