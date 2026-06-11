from pydantic import BaseModel, Field

from app.schemas.medal import MedalBase


class _M2CoreMedalBase(BaseModel):
    compatibility_bonus: int = Field(default=0, examples=[4])

    skill_id: int
    attribute_id: int


class M2CoreMedalRead(_M2CoreMedalBase, MedalBase):
    id: int
    medal_id: int


class M2CoreMedalDetail(_M2CoreMedalBase, MedalBase):
    id: int


class _M2CoreMedalCreateFromMedalId(_M2CoreMedalBase):
    medal_id: int


class _M2CoreMedalCreateFromName(_M2CoreMedalBase):
    name: str = Field(examples=["Kraken"])


M2CoreMedalCreate = _M2CoreMedalCreateFromMedalId | _M2CoreMedalCreateFromName


class M2CoreMedalUpdate(_M2CoreMedalBase):
    compatibility_bonus: int | None = None
    skill_id: int | None = None
    attribute_id: int | None = None
    medal_id: int | None = None
