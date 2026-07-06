from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.attribute import Attribute
from app.schemas.attribute import (
    AttributeCreate,
    AttributePaginatedList,
    AttributeRead,
    AttributeUpdate,
)
from app.schemas.attribution import (
    Attribution,
    MedabotsWikiAttribution,
    MedapediaAttribution,
    ResponseWithAttribution,
)
from app.services import attribute_service

router = APIRouter(prefix="/api/v1", tags=["attributes"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


@router.get("/attributes")
async def read_attributes(
    response: Response,
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> ResponseWithAttribution[AttributePaginatedList]:
    total, attributes = await attribute_service.get_attributes(session, offset, limit)
    has_more = offset + len(attributes) < total

    paginated_list = AttributePaginatedList(
        attributes=[
            AttributeRead.model_validate(attribute) for attribute in attributes
        ],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )

    set_additional_attribution_headers(response)
    attributions, attribution_notes = get_attributions_with_notes()

    return ResponseWithAttribution(
        data=paginated_list,
        attributions=attributions,
        attribution_notes=attribution_notes,
    )


@router.get("/attributes/{id}")
async def read_attribute(
    response: Response, id: int, session: SessionDep
) -> ResponseWithAttribution[AttributeRead]:
    attribute = await attribute_service.get_attribute(session, id)

    if attribute is None:
        raise HTTPException(status_code=404, detail="Attribute not found")

    set_additional_attribution_headers(response)
    attributions, attribution_notes = get_attributions_with_notes()

    return ResponseWithAttribution(
        data=AttributeRead.model_validate(attribute),
        attributions=attributions,
        attribution_notes=attribution_notes,
    )


@router.post("/attributes", response_model=AttributeRead, status_code=201)
async def create_attribute(
    attribute_create: AttributeCreate, session: SessionDep, _: ValidateWriteKey
) -> Attribute:
    return await attribute_service.create_attribute(session, attribute_create)


@router.patch("/attributes/{id}", response_model=AttributeRead)
async def update_attribute(
    id: int,
    attribute_update: AttributeUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> Attribute:
    attribute = await attribute_service.update_attribute(session, id, attribute_update)

    if attribute is None:
        raise HTTPException(status_code=404, detail="Attribute not found")

    return attribute


@router.delete("/attributes/{id}", status_code=204)
async def delete_attribute(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await attribute_service.delete_attribute(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="Attribute not found")


def get_attributions_with_notes() -> tuple[list[Attribution], str]:
    medapedia_attribution = MedapediaAttribution(
        source_url="https://medarot.meowcorp.us/wiki/Medals_in_Medarot_2_Core"
    )
    medabots_wiki_attribution = MedabotsWikiAttribution(
        source_url="https://medabots.fandom.com/wiki/Attribute"
    )
    attributions = [medapedia_attribution, medabots_wiki_attribution]
    attribution_notes = '"name" field comes from https://medarot.meowcorp.us/wiki/Medals_in_Medarot_2_Core, "japanese" field comes from https://medabots.fandom.com/wiki/Attribute'

    return (attributions, attribution_notes)


def set_additional_attribution_headers(response) -> None:
    response.headers["X-Additional-License"] = "CC BY-SA 3.0"
    response.headers["X-Additional-License-URL"] = (
        "https://creativecommons.org/licenses/by-sa/3.0/"
    )
