from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.medarot import Medarot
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


@router.get("/medarots", response_model=MedarotPaginatedList)
async def read_medarots(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> MedarotPaginatedList:
    total, medarots = await medarot_service.get_medarots(session, offset, limit)
    has_more = offset + len(medarots) < total

    return MedarotPaginatedList(
        medarots=[MedarotRead.model_validate(medarot) for medarot in medarots],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )


@router.get("/medarots/{id}", response_model=MedarotRead)
async def read_medarot(id: int, session: SessionDep) -> Medarot:
    medarot = await medarot_service.get_medarot(session, id)

    if medarot is None:
        raise HTTPException(status_code=404, detail="Medarot not found")

    return medarot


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
