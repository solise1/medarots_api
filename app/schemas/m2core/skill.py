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


class M2CoreSkillDetail(_M2CoreSkillBase, SkillBase):
    id: int


class M2CoreSkillBaseCreate(_M2CoreSkillBase):
    pass


class M2CoreSkillBaseUpdate(_M2CoreSkillBase):
    description: str | None = None
    proximity: bool | None = None
    attack: bool | None = None
