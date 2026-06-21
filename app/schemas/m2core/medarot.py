from pydantic import BaseModel, Field, PositiveInt, model_validator

from app.schemas.medarot import MedarotBase


class _M2CoreMedarotBase(BaseModel):
    ingame_name: str = Field(title="Official English name", examples=["Noctobat"])
    model_number: str = Field(examples=["BAT-1"])


class M2CoreMedarotRead(_M2CoreMedarotBase):
    id: PositiveInt
    medarot_id: PositiveInt


class M2CoreMedarotDetail(BaseModel):
    m2core_medarot_data: M2CoreMedarotRead
    general_medarot_data: MedarotBase


class M2CoreMedarotCreate(_M2CoreMedarotBase):
    medarot_id: PositiveInt | None
    name: str | None = Field(examples=["Gaufbullet"], default=None)

    @model_validator(mode="after")
    def check_medarot_id_or_name(self):
        if self.medarot_id is None and self.name is None:
            raise ValueError("Either 'medarot_id' or 'name' is required")
        return self


class M2CoreMedarotUpdate(_M2CoreMedarotBase):
    ingame_name: str | None = None
    model_number: str | None = None
    medarot_id: PositiveInt | None = None


class M2CoreMedarotPaginatedList(BaseModel):
    m2core_medarots: list[M2CoreMedarotRead]
    total: int
    offset: int
    limit: int
    has_more: bool
