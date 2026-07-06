from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    NonNegativeInt,
    PositiveInt,
    model_validator,
)

from app.schemas.medal import MedalRead


class _M2CoreMedalBase(BaseModel):
    ingame_name: str = Field(title="Official English name", examples=["Squid"])
    letter: str | None = Field(examples=["I"], max_length=1)
    compatibility_bonus: int = Field(default=0, examples=[7])

    m2core_skill_id: PositiveInt = Field(
        title="M2Core Skill Id",
        description="Represents the in-game Target/Aim. For example, the Kabuto medal prioritizes targetting Medarots with the Strike medaparts.",
        default=1,
        examples=[1],
    )
    m2core_attribute_id: PositiveInt


class M2CoreMedalRead(_M2CoreMedalBase):
    model_config = ConfigDict(from_attributes=True)

    id: PositiveInt
    medal_id: PositiveInt


class M2CoreMedalData(_M2CoreMedalBase):
    id: PositiveInt


class M2CoreMedalDetail(BaseModel):
    m2core_medal_data: M2CoreMedalData
    general_medal_data: MedalRead


class M2CoreMedalCreate(_M2CoreMedalBase):
    medal_id: PositiveInt | None = None
    name: str | None = Field(examples=["Kraken"], default=None)

    @model_validator(mode="after")
    def check_medal_id_or_name(self):
        if self.medal_id is None and self.name is None:
            raise ValueError("Either 'medal_id' or 'name' is required")
        return self


class M2CoreMedalUpdate(_M2CoreMedalBase):
    ingame_name: str | None = None
    letter: str | None = None
    compatibility_bonus: int | None = None
    m2core_skill_id: PositiveInt | None = None
    m2core_attribute_id: PositiveInt | None = None
    medal_id: PositiveInt | None = None


class M2CoreMedalPaginatedList(BaseModel):
    m2core_medals: list[M2CoreMedalRead]
    total: NonNegativeInt
    offset: NonNegativeInt
    limit: NonNegativeInt
    has_more: bool
