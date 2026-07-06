from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.m2core.medarot import M2CoreMedarot
from app.schemas.attribution import (
    Attribution,
    MedapediaAttribution,
    ResponseWithAttribution,
)
from app.schemas.m2core.medarot import (
    M2CoreMedarotCreate,
    M2CoreMedarotData,
    M2CoreMedarotDetail,
    M2CoreMedarotPaginatedList,
    M2CoreMedarotRead,
    M2CoreMedarotUpdate,
)
from app.schemas.medarot import MedarotRead
from app.services.m2core import medarot_service
from app.services.m2core.internal_dependencies import DependencyNotFoundError

router = APIRouter(prefix="/api/v1/m2core", tags=["m2core_medarots"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


@router.get("/medarots")
async def read_medarots(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> ResponseWithAttribution[M2CoreMedarotPaginatedList]:
    total, medarots = await medarot_service.get_medarots(session, offset, limit)
    has_more = offset + len(medarots) < total

    paginated_list = M2CoreMedarotPaginatedList(
        m2core_medarots=[
            M2CoreMedarotRead.model_validate(medarot) for medarot in medarots
        ],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )

    attribution, notes = get_attribution_with_notes()

    return ResponseWithAttribution(
        data=paginated_list, attributions=[attribution], attribution_notes=notes
    )


@router.get("/medarots/{id}")
async def read_medarot(
    id: int, session: SessionDep, detail: bool = False
) -> ResponseWithAttribution[M2CoreMedarotRead | M2CoreMedarotDetail]:
    if detail:
        medarot = await read_medarot_detail(id, session)
    else:
        medarot = await read_medarot_lean(id, session)

    if medarot is None:
        raise HTTPException(status_code=404, detail="M2CoreMedarot not found")

    attribution, notes = get_attribution_with_notes()

    return ResponseWithAttribution(
        data=medarot, attributions=[attribution], attribution_notes=notes
    )


@router.post("/medarots", response_model=M2CoreMedarotRead, status_code=201)
async def create_medarot(
    medarot_create: M2CoreMedarotCreate, session: SessionDep, _: ValidateWriteKey
) -> M2CoreMedarot:
    try:
        return await medarot_service.create_medarot(session, medarot_create)
    except DependencyNotFoundError:
        raise HTTPException(
            status_code=404, detail="Medarot not found with the id or name provided"
        )


@router.patch("/medarots/{id}", response_model=M2CoreMedarotRead)
async def update_medarot(
    id: int,
    medarot_update: M2CoreMedarotUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> M2CoreMedarot:
    medarot = await medarot_service.update_medarot(session, id, medarot_update)

    if medarot is None:
        raise HTTPException(status_code=404, detail="M2CoreMedarot not found")

    return medarot


@router.delete("/medarots/{id}", status_code=204)
async def delete_medarot(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await medarot_service.delete_medarot(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="M2CoreMedarot not found")


# Helpers
def get_attribution_with_notes() -> tuple[Attribution, str]:
    attribution = MedapediaAttribution(
        source_url="https://medarot.meowcorp.us/wiki/Medarots_in_Medarot_2_Core"
    )
    notes = "Some in-game names were changed to match the game better"
    return (attribution, notes)


async def read_medarot_detail(
    id: int, session: SessionDep
) -> M2CoreMedarotDetail | None:
    medarot = await medarot_service.get_medarot_with_detail(session, id)

    if medarot is None:
        return

    m2core = M2CoreMedarotData.model_validate(medarot)
    general = MedarotRead.model_validate(medarot.medarot)

    return M2CoreMedarotDetail(m2core_medarot_data=m2core, general_medarot_data=general)


async def read_medarot_lean(id: int, session: SessionDep) -> M2CoreMedarotRead | None:
    medarot = await medarot_service.get_medarot(session, id)

    if medarot is None:
        return

    return M2CoreMedarotRead.model_validate(medarot)
