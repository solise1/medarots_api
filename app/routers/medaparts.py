from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.medapart import Medapart
from app.schemas.medapart import (
    MedapartCreate,
    MedapartPaginatedList,
    MedapartRead,
    MedapartUpdate,
)
from app.services import medapart_service

router = APIRouter(prefix="/api/v1", tags=["medaparts"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


@router.get("/medaparts", response_model=MedapartPaginatedList)
async def read_medaparts(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> MedapartPaginatedList:
    total, medaparts = await medapart_service.get_medaparts(session, offset, limit)
    has_more = offset + len(medaparts) < total

    return MedapartPaginatedList(
        medaparts=[MedapartRead.model_validate(medapart) for medapart in medaparts],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )


@router.get("/medaparts/{id}", response_model=MedapartRead)
async def read_medapart(id: int, session: SessionDep) -> Medapart:
    medapart = await medapart_service.get_medapart(session, id)

    if medapart is None:
        raise HTTPException(status_code=404, detail="Medapart not found")

    return medapart


@router.post("/medaparts", response_model=MedapartRead, status_code=201)
async def create_medapart(
    medapart_create: MedapartCreate, session: SessionDep, _: ValidateWriteKey
) -> Medapart:
    return await medapart_service.create_medapart(session, medapart_create)


@router.patch("/medaparts/{id}", response_model=MedapartRead)
async def update_medapart(
    id: int,
    medapart_update: MedapartUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> Medapart:
    medapart = await medapart_service.update_medapart(session, id, medapart_update)

    if medapart is None:
        raise HTTPException(status_code=404, detail="Medapart not found")

    return medapart


@router.delete("/medaparts/{id}", status_code=204)
async def delete_medapart(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await medapart_service.delete_medapart(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="Medapart not found")
