from pydantic import BaseModel, Field

from app.schemas.leg_type import LegTypeBase


class _M2CoreLegTypeBase(BaseModel):
    description: str = Field(
        examples=['Best when battling in "Plains" & "Desert" fields.']
    )


class M2CoreLegTypeRead(_M2CoreLegTypeBase, LegTypeBase):
    id: int
    leg_type_id: int


class M2CoreLegTypeDetail(_M2CoreLegTypeBase, LegTypeBase):
    id: int


class _M2CoreLegTypeCreateFromLegTypeId(_M2CoreLegTypeBase):
    leg_type_id: int


class _M2CoreLegTypeCreateFromName(_M2CoreLegTypeBase):
    name: str = Field(examples=["Kraken"])


M2CoreLegTypeCreate = _M2CoreLegTypeCreateFromLegTypeId | _M2CoreLegTypeCreateFromName


class M2CoreLegTypeUpdate(_M2CoreLegTypeBase):
    description: str | None = None
    leg_type_id: int | None = None
