from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.leg_type import LegType
from app.schemas.attribution import (
    Attribution,
    MedapediaAttribution,
    ResponseWithAttribution,
)
from app.schemas.leg_type import (
    LegTypeCreate,
    LegTypePaginatedList,
    LegTypeRead,
    LegTypeUpdate,
)
from app.services import leg_type_service

router = APIRouter(prefix="/api/v1", tags=["leg_types"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


@router.get("/leg_types")
async def read_leg_types(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> ResponseWithAttribution[LegTypePaginatedList]:
    total, leg_types = await leg_type_service.get_leg_types(session, offset, limit)
    has_more = offset + len(leg_types) < total

    paginated_list = LegTypePaginatedList(
        leg_types=[LegTypeRead.model_validate(leg_type) for leg_type in leg_types],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )

    attributions, attribution_notes = get_attributions_with_notes()

    return ResponseWithAttribution(
        data=paginated_list,
        attributions=attributions,
        attribution_notes=attribution_notes,
    )


@router.get("/leg_types/{id}")
async def read_leg_type(
    id: int, session: SessionDep
) -> ResponseWithAttribution[LegTypeRead]:
    leg_type = await leg_type_service.get_leg_type(session, id)

    if leg_type is None:
        raise HTTPException(status_code=404, detail="LegType not found")

    attributions, attribution_notes = get_attributions_with_notes()

    return ResponseWithAttribution(
        data=LegTypeRead.model_validate(leg_type),
        attributions=attributions,
        attribution_notes=attribution_notes,
    )


@router.post("/leg_types", response_model=LegTypeRead, status_code=201)
async def create_leg_type(
    leg_type_create: LegTypeCreate, session: SessionDep, _: ValidateWriteKey
) -> LegType:
    return await leg_type_service.create_leg_type(session, leg_type_create)


@router.patch("/leg_types/{id}", response_model=LegTypeRead)
async def update_leg_type(
    id: int,
    leg_type_update: LegTypeUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> LegType:
    leg_type = await leg_type_service.update_leg_type(session, id, leg_type_update)

    if leg_type is None:
        raise HTTPException(status_code=404, detail="LegType not found")

    return leg_type


@router.delete("/leg_types/{id}", status_code=204)
async def delete_leg_type(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await leg_type_service.delete_leg_type(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="LegType not found")


def get_attributions_with_notes() -> tuple[list[Attribution], str]:
    urls = (
        "https://medarot.meowcorp.us/wiki/Leg_type",
        "https://medarot.meowcorp.us/wiki/Bipedal",
        "https://medarot.meowcorp.us/wiki/Multi-leg",
        "https://medarot.meowcorp.us/wiki/Wheeled",
        "https://medarot.meowcorp.us/wiki/Tank",
        "https://medarot.meowcorp.us/wiki/Hover",
        "https://medarot.meowcorp.us/wiki/Flying",
        "https://medarot.meowcorp.us/wiki/Aquatic",
    )

    attributions: list[Attribution] = [
        MedapediaAttribution(source_url=url) for url in urls
    ]

    attribution_notes = "The name fields come from https://medarot.meowcorp.us/wiki/Leg_type, while their Japanese name comes from individual pages also listed."

    return (attributions, attribution_notes)
