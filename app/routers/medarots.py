from typing import Annotated, Sequence

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session

from app.db.session import get_session
from app.models.medarot import Medarot, MedarotCreate, MedarotList, MedarotUpdate
from app.services import medarot_service
from app.auth import validate_write_key

router = APIRouter(prefix="/api/v1", tags=["medarots"])
SessionDep = Annotated[Session, Depends(get_session)]


@router.get("/medarots/", response_model=list[MedarotList])
async def read_medarots(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=120)] = 10,
) -> Sequence[Medarot]:
    return medarot_service.get_medarots(session, offset, limit)


@router.get("/medarots/{name}")
async def read_medarot(name: str, session: SessionDep) -> Medarot:
    medarot = medarot_service.get_medarot(name, session)
    if medarot is None:
        raise HTTPException(status_code=404, detail="Medarot not found")
    return medarot


@router.post("/medarots/")
async def create_medarot(medarot: MedarotCreate, session: SessionDep, _: Annotated[bool, Depends(validate_write_key)]) -> Medarot:
    return medarot_service.create_medarot(medarot, session)


@router.patch("/medabots/{name}")
async def update_medarot(name: str, medarot_update: MedarotUpdate, session: SessionDep, _: Annotated[bool, Depends(validate_write_key)]) -> Medarot:
    medarot = medarot_service.update_medarot(name, medarot_update, session)
    if medarot is None:
        raise HTTPException(status_code=404, detail="Medarot not found")
    return medarot


@router.delete("/medabots/{id}", status_code=204)
async def delete_medarot(id: int, session: SessionDep, _: Annotated[bool, Depends(validate_write_key)]) -> None:
    if not medarot_service.delete_medarot(id, session):
        raise HTTPException(status_code=404, detail="Medarot not found")
