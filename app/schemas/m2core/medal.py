from pydantic import BaseModel, Field, model_validator

from app.schemas.medal import MedalBase


class _M2CoreMedalBase(BaseModel):
    compatibility_bonus: int = Field(default=0, examples=[4])

    m2core_skill_id: int
    attribute_id: int


class M2CoreMedalRead(_M2CoreMedalBase):
    id: int
    medal_id: int


class M2CoreMedalDetail(BaseModel):
    m2core_medal_data: M2CoreMedalRead
    general_medal_data: MedalBase


class M2CoreMedalCreate(_M2CoreMedalBase):
    medal_id: int | None = None
    name: str | None = Field(examples=["Kraken"], default=None)

    @model_validator(mode="after")
    def check_medal_id_or_name(self):
        if self.medal_id is None and self.name is None:
            raise ValueError("Either 'medal_id' or 'name' is required")
        return self


class M2CoreMedalUpdate(_M2CoreMedalBase):
    compatibility_bonus: int | None = None
    m2core_skill_id: int | None = None
    attribute_id: int | None = None
    medal_id: int | None = None


class M2CoreMedalPaginatedList(BaseModel):
    m2core_medals: list[M2CoreMedalRead]
    total: int
    offset: int
    limit: int
    has_more: bool
