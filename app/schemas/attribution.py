from typing import Generic, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")


class MedapediaAttribution(BaseModel):
    source_url: str = "https://medarot.meowcorp.us/wiki/{page}"
    source_name: str = "Medapedia"
    license: str = "CC BY-NC-SA 3.0"
    license_url: str = "https://creativecommons.org/licenses/by-nc-sa/3.0/"


class MedabotsWikiAttribution(BaseModel):
    source_url: str = "https://medabots.fandom.com/wiki/{page}"
    source_name: str = "Medabots Wiki"
    license: str = "CC BY-SA 3.0"
    license_url: str = "https://creativecommons.org/licenses/by-sa/3.0/"


class OriginalAttribution(BaseModel):
    source_url: str = "https://github.com/solise1/medarots_api/"
    source_name: str = "Sol Ise"
    license: str = "CC BY-NC-SA 3.0"
    license_url: str = "https://creativecommons.org/licenses/by-nc-sa/3.0/"


Attribution = MedapediaAttribution | MedabotsWikiAttribution | OriginalAttribution


class ResponseWithAttribution(BaseModel, Generic[T]):
    data: T
    attributions: list[Attribution]
    attribution_notes: str | None = Field(
        examples=["X field comes from A, Y field comes from B"], default=None
    )
    trademark_notice: str = "The Medarot franchise and all associated characters, names, and indicia are trademarks of Imagineer Co., Ltd.. This API is a fan-created resource and is not endorsed by, affiliated with, or sponsored by Imagineer Co., Ltd.."
