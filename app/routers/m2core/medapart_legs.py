from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.m2core.medapart_legs import M2CoreLegs
from app.schemas.attribution import (
    OriginalAttribution,
    ResponseWithAttribution,
)
from app.schemas.m2core.medapart_legs import (
    M2CoreLegsCreate,
    M2CoreLegsData,
    M2CoreLegsDetail,
    M2CoreLegsPaginatedList,
    M2CoreLegsRead,
    M2CoreLegsUpdate,
)
from app.schemas.medapart import MedapartRead
from app.services.m2core import medapart_legs_service
from app.services.m2core.internal_dependencies import DependencyNotFoundError

router = APIRouter(prefix="/api/v1/m2core", tags=["m2core_medapart_legs"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


@router.get("/medaparts/legs")
async def read_many_legs(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> ResponseWithAttribution[M2CoreLegsPaginatedList]:
    total, legs = await medapart_legs_service.get_many_legs(session, offset, limit)
    has_more = offset + len(legs) < total

    paginated_list = M2CoreLegsPaginatedList(
        m2core_legs=[M2CoreLegsRead.model_validate(leg) for leg in legs],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )
    attribution = get_attribution()
    return ResponseWithAttribution(data=paginated_list, attributions=[attribution])


@router.get("/medaparts/legs/{id}")
async def read_legs(
    id: int, session: SessionDep, detail: bool = False
) -> ResponseWithAttribution[M2CoreLegsRead | M2CoreLegsDetail]:
    if detail:
        legs = await read_legs_detail(id, session)
    else:
        legs = await read_legs_lean(id, session)

    if legs is None:
        raise HTTPException(status_code=404, detail="M2CoreLegs not found")

    attribution = get_attribution()
    return ResponseWithAttribution(data=legs, attributions=[attribution])


@router.post("/medaparts/legs", response_model=M2CoreLegsRead, status_code=201)
async def create_legs(
    legs_create: M2CoreLegsCreate, session: SessionDep, _: ValidateWriteKey
) -> M2CoreLegs:
    try:
        return await medapart_legs_service.create_legs(session, legs_create)
    except DependencyNotFoundError:
        raise HTTPException(
            status_code=404, detail="Medarot not found with the id or name provided"
        )


@router.patch("/medaparts/legs/{id}", response_model=M2CoreLegsRead)
async def update_legs(
    id: int,
    legs_update: M2CoreLegsUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> M2CoreLegs:
    legs = await medapart_legs_service.update_legs(session, id, legs_update)

    if legs is None:
        raise HTTPException(status_code=404, detail="M2CoreLegs not found")

    return legs


@router.delete("/medaparts/legs/{id}", status_code=204)
async def delete_legs(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await medapart_legs_service.delete_legs(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="M2CoreLegs not found")


# Helpers
def get_attribution():
    return OriginalAttribution()


async def read_legs_detail(id: int, session: SessionDep) -> M2CoreLegsDetail | None:
    legs = await medapart_legs_service.get_legs_with_detail(session, id)

    if legs is None:
        return

    m2core = M2CoreLegsData.model_validate(legs)
    general = MedapartRead.model_validate(legs.medapart)

    return M2CoreLegsDetail(m2core_legs_data=m2core, general_medapart_data=general)


async def read_legs_lean(id: int, session: SessionDep) -> M2CoreLegsRead | None:
    legs = await medapart_legs_service.get_legs(session, id)

    if legs is None:
        return

    return M2CoreLegsRead.model_validate(legs)
