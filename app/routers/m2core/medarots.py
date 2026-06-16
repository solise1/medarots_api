from typing import Annotated, Sequence

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel.ext.asyncio.session import AsyncSession

from app.db.session import get_session
from app.models.medarot import Medarot, MedarotCreate, MedarotList, MedarotUpdate
from app.services import medarot_service
from app.auth import validate_write_key

router = APIRouter(prefix="/api/v1", tags=["medarots"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


@router.get("/medarots/", response_model=list[MedarotList])
async def read_medarots(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=120)] = 10,
) -> Sequence[Medarot]:
    return await medarot_service.get_medarots(session, offset, limit)


@router.get("/medarots/{model_number}")
async def read_medarot(model_number: str, session: SessionDep) -> Medarot:
    medarot = await medarot_service.get_medarot(model_number, session)
    if medarot is None:
        raise HTTPException(status_code=404, detail="Medarot not found")
    return medarot


@router.post("/medarots/")
async def create_medarot(medarot: MedarotCreate, session: SessionDep, _: ValidateWriteKey) -> Medarot:
    return await medarot_service.create_medarot(medarot, session)


@router.patch("/medabots/{model_number}")
async def update_medarot(model_number: str, medarot_update: MedarotUpdate, session: SessionDep, _: ValidateWriteKey) -> Medarot:
    medarot = await medarot_service.update_medarot(model_number, medarot_update, session)
    if medarot is None:
        raise HTTPException(status_code=404, detail="Medarot not found")
    return medarot


@router.delete("/medabots/{model_number}", status_code=204)
async def delete_medarot(model_number: str, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await medarot_service.delete_medarot(model_number, session)
    if not success:
        raise HTTPException(status_code=404, detail="Medarot not found")
