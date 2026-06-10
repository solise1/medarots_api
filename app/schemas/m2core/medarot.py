from pydantic import BaseModel, Field

from app.schemas.medarot import MedarotBase


class _M2CoreMedarotBase(BaseModel):
    model_number: str = Field(examples=["BAT-1"])


class M2CoreMedarotRead(_M2CoreMedarotBase):
    id: int
    medarot_id: int


class M2CoreMedarotDetail(_M2CoreMedarotBase, MedarotBase):
    id: int


class _M2CoreMedarotCreateFromMedarotId(_M2CoreMedarotBase):
    medarot_id: int


class _M2CoreMedarotCreateFromName(_M2CoreMedarotBase):
    name: str = Field(examples=["Gaufbullet"])


class _M2CoreMedarotCreateFromJapanese(_M2CoreMedarotBase):
    japanese: str = Field(examples=["ゴーフバレット"])


class _M2CoreMedarotCreateFromEnglish(_M2CoreMedarotBase):
    english: str = Field(examples=["Noctobat"])


M2CoreMedarotCreate = (
    _M2CoreMedarotCreateFromMedarotId
    | _M2CoreMedarotCreateFromName
    | _M2CoreMedarotCreateFromJapanese
    | _M2CoreMedarotCreateFromEnglish
)


class M2CoreMedarotUpdate(_M2CoreMedarotBase):
    model_number: str | None = None
    medarot_id: int | None = None
