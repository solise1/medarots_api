from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.medarot import Medarot
from app.schemas.attribution import (
    Attribution,
    MedapediaAttribution,
    ResponseWithAttribution,
)
from app.schemas.medarot import (
    MedarotCreate,
    MedarotPaginatedList,
    MedarotRead,
    MedarotUpdate,
)
from app.services import medarot_service

router = APIRouter(prefix="/api/v1", tags=["medarots"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


@router.get("/medarots")
async def read_medarots(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> ResponseWithAttribution[MedarotPaginatedList]:
    total, medarots = await medarot_service.get_medarots(session, offset, limit)
    has_more = offset + len(medarots) < total

    medarot_list: list[MedarotRead] = []
    attributions: list[Attribution] = []
    for medarot in medarots:
        medarot_list.append(MedarotRead.model_validate(medarot))
        attributions.append(build_attribution_from_medarot(medarot))

    data = MedarotPaginatedList(
        medarots=medarot_list,
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )

    return ResponseWithAttribution(data=data, attributions=attributions)


@router.get("/medarots/{id}")
async def read_medarot(
    id: int, session: SessionDep
) -> ResponseWithAttribution[MedarotRead]:
    medarot = await medarot_service.get_medarot(session, id)

    if medarot is None:
        raise HTTPException(status_code=404, detail="Medarot not found")

    attribution = build_attribution_from_medarot(medarot)

    return ResponseWithAttribution(
        data=MedarotRead.model_validate(medarot), attributions=[attribution]
    )


@router.post("/medarots", response_model=MedarotRead, status_code=201)
async def create_medarot(
    medarot_create: MedarotCreate, session: SessionDep, _: ValidateWriteKey
) -> Medarot:
    return await medarot_service.create_medarot(session, medarot_create)


@router.patch("/medarots/{id}", response_model=MedarotRead)
async def update_medarot(
    id: int,
    medarot_update: MedarotUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> Medarot:
    medarot = await medarot_service.update_medarot(session, id, medarot_update)

    if medarot is None:
        raise HTTPException(status_code=404, detail="Medarot not found")

    return medarot


@router.delete("/medarots/{id}", status_code=204)
async def delete_medarot(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await medarot_service.delete_medarot(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="Medarot not found")


def build_attribution_from_medarot(medarot: Medarot):
    page = medarot.name.replace(" ", "_")

    if medarot.name == "Metabee":
        page += "_(KBT-1)"
    elif medarot.name == "Rokusho":
        page += "_(KWG-1)"

    source_url = f"https://medarot.meowcorp.us/wiki/{page}"
    return MedapediaAttribution(source_url=source_url)
