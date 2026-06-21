from pydantic import BaseModel, Field, PositiveInt, model_validator

from app.schemas.attribute import AttributeBase


class _M2CoreAttributeBase(BaseModel):
    ingame_name: str = Field(title="Official English name", examples=["Grapple"])


class M2CoreAttributeRead(_M2CoreAttributeBase):
    id: PositiveInt
    attribute_id: PositiveInt


class M2CoreAttributeDetail(BaseModel):
    m2core_attribute_data: M2CoreAttributeRead
    general_attribute_data: AttributeBase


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
    total: int
    offset: int
    limit: int
    has_more: bool
