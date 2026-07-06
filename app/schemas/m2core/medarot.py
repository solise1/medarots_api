from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    NonNegativeInt,
    PositiveInt,
    model_validator,
)

from app.schemas.medarot import MedarotRead


class _M2CoreMedarotBase(BaseModel):
    ingame_name: str = Field(title="Official English name", examples=["Noctobat"])
    model_number: str = Field(examples=["BAT-1"])


class M2CoreMedarotRead(_M2CoreMedarotBase):
    model_config = ConfigDict(from_attributes=True)

    id: PositiveInt
    medarot_id: PositiveInt


class M2CoreMedarotData(_M2CoreMedarotBase):
    id: PositiveInt


class M2CoreMedarotDetail(BaseModel):
    m2core_medarot_data: M2CoreMedarotData
    general_medarot_data: MedarotRead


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
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
