from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    NonNegativeInt,
    PositiveInt,
    model_validator,
)

from app.schemas.attribute import AttributeRead


class _M2CoreAttributeBase(BaseModel):
    ingame_name: str = Field(title="Official English name", examples=["Grapple"])


class M2CoreAttributeRead(_M2CoreAttributeBase):
    model_config = ConfigDict(from_attributes=True)

    id: PositiveInt
    attribute_id: PositiveInt


class M2CoreAttributeData(_M2CoreAttributeBase):
    id: PositiveInt


class M2CoreAttributeDetail(BaseModel):
    m2core_attribute_data: M2CoreAttributeData
    general_attribute_data: AttributeRead


class M2CoreAttributeCreate(_M2CoreAttributeBase):
    ingame_name: str = Field(title="Official English name", examples=["Grapple"])
    attribute_id: PositiveInt | None = None
    name: str | None = Field(examples=["Fight"], default=None)

    @model_validator(mode="after")
    def check_attribute_id_or_name(self):
        if self.attribute_id is None and self.name is None:
            raise ValueError("Either 'attribute_id' or 'name' is required")
        return self


class M2CoreAttributeUpdate(BaseModel):
    ingame_name: str | None = None
    attribute_id: PositiveInt | None = None


class M2CoreAttributePaginatedList(BaseModel):
    m2core_attributes: list[M2CoreAttributeRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
