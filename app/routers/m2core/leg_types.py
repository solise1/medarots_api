from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.m2core.leg_type import M2CoreLegType
from app.schemas.attribution import OriginalAttribution, ResponseWithAttribution
from app.schemas.leg_type import LegTypeRead
from app.schemas.m2core.leg_type import (
    M2CoreLegTypeCreate,
    M2CoreLegTypeData,
    M2CoreLegTypeDetail,
    M2CoreLegTypePaginatedList,
    M2CoreLegTypeRead,
    M2CoreLegTypeUpdate,
)
from app.services.m2core import leg_type_service
from app.services.m2core.internal_dependencies import DependencyNotFoundError

router = APIRouter(prefix="/api/v1/m2core", tags=["m2core_leg_types"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


@router.get("/leg_types")
async def read_leg_types(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> ResponseWithAttribution[M2CoreLegTypePaginatedList]:
    total, leg_types = await leg_type_service.get_leg_types(session, offset, limit)
    has_more = offset + len(leg_types) < total

    paginated_list = M2CoreLegTypePaginatedList(
        m2core_leg_types=[
            M2CoreLegTypeRead.model_validate(leg_type) for leg_type in leg_types
        ],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )
    attribution = get_attribution()
    return ResponseWithAttribution(data=paginated_list, attributions=[attribution])


@router.get("/leg_types/{id}")
async def read_leg_type(
    id: int, session: SessionDep, detail: bool = False
) -> ResponseWithAttribution[M2CoreLegTypeRead | M2CoreLegTypeDetail]:
    if detail:
        leg_type = await read_leg_type_detail(id, session)
    else:
        leg_type = await read_leg_type_lean(id, session)

    if leg_type is None:
        raise HTTPException(status_code=404, detail="M2CoreLegType not found")

    attribution = get_attribution()
    return ResponseWithAttribution(data=leg_type, attributions=[attribution])


@router.post("/leg_types", response_model=M2CoreLegTypeRead, status_code=201)
async def create_leg_type(
    leg_type_create: M2CoreLegTypeCreate, session: SessionDep, _: ValidateWriteKey
) -> M2CoreLegType:
    try:
        return await leg_type_service.create_leg_type(session, leg_type_create)
    except DependencyNotFoundError:
        raise HTTPException(
            status_code=404, detail="Medal not found with the id or name provided"
        )


@router.patch("/leg_types/{id}", response_model=M2CoreLegTypeRead)
async def update_leg_type(
    id: int,
    leg_type_update: M2CoreLegTypeUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> M2CoreLegType:
    leg_type = await leg_type_service.update_leg_type(session, id, leg_type_update)

    if leg_type is None:
        raise HTTPException(status_code=404, detail="M2CoreLegType not found")

    return leg_type


@router.delete("/leg_types/{id}", status_code=204)
async def delete_leg_type(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await leg_type_service.delete_leg_type(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="M2CoreLegType not found")


# Helpers
def get_attribution():
    return OriginalAttribution()


async def read_leg_type_detail(
    id: int, session: SessionDep
) -> M2CoreLegTypeDetail | None:
    leg_type = await leg_type_service.get_leg_type_with_detail(session, id)

    if leg_type is None:
        return

    m2core = M2CoreLegTypeData.model_validate(leg_type)
    general = LegTypeRead.model_validate(leg_type.leg_type)

    return M2CoreLegTypeDetail(
        m2core_leg_type_data=m2core, general_leg_type_data=general
    )


async def read_leg_type_lean(id: int, session: SessionDep) -> M2CoreLegTypeRead | None:
    leg_type = await leg_type_service.get_leg_type(session, id)

    if leg_type is None:
        return

    return M2CoreLegTypeRead.model_validate(leg_type)
