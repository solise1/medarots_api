from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    NonNegativeInt,
    PositiveInt,
    model_validator,
)

from app.schemas.leg_type import LegTypeRead


class _M2CoreLegTypeBase(BaseModel):
    ingame_name: str = Field(title="Official English name", examples=["Air"])
    description: str = Field(
        examples=['Best when battling in "Plains" & "Desert" fields.']
    )


class M2CoreLegTypeRead(_M2CoreLegTypeBase):
    model_config = ConfigDict(from_attributes=True)

    id: PositiveInt
    leg_type_id: PositiveInt


class M2CoreLegTypeData(_M2CoreLegTypeBase):
    id: PositiveInt


class M2CoreLegTypeDetail(BaseModel):
    m2core_leg_type_data: M2CoreLegTypeData
    general_leg_type_data: LegTypeRead


class M2CoreLegTypeCreate(_M2CoreLegTypeBase):
    leg_type_id: PositiveInt | None = None
    name: str | None = Field(examples=["Kraken"], default=None)

    @model_validator(mode="after")
    def check_leg_type_id_or_name(self):
        if self.leg_type_id is None and self.name is None:
            raise ValueError("Either 'leg_type_id' or 'name' is required")
        return self


class M2CoreLegTypeUpdate(_M2CoreLegTypeBase):
    ingame_name: str | None = None
    description: str | None = None
    leg_type_id: PositiveInt | None = None


class M2CoreLegTypePaginatedList(BaseModel):
    m2core_leg_types: list[M2CoreLegTypeRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
