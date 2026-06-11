from pydantic import BaseModel, Field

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


class M2CoreSkillDetail(_M2CoreSkillBase, SkillBase):
    id: int


class _M2CoreSkillCreateFromSkillId(_M2CoreSkillBase):
    skill_id: int


class _M2CoreSkillCreateFromName(_M2CoreSkillBase):
    name: str = Field(examples=["Strike"])


M2CoreSkillCreate = _M2CoreSkillCreateFromSkillId | _M2CoreSkillCreateFromName


class M2CoreSkillUpdate(_M2CoreSkillBase):
    description: str | None = None
    proximity: bool | None = None
    attack: bool | None = None
    skill_id: int | None = None
