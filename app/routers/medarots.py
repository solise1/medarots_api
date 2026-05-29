from typing import Annotated, Sequence

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session

from app.db.session import get_session
from app.models.medarot import Medarot, MedarotCreate, MedarotList, MedarotUpdate
from app.services import medarot_service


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
def create_medarot(medarot: MedarotCreate, session: SessionDep) -> Medarot:
    return medarot_service.create_medarot(medarot, session)


@router.patch("/medabots/{name}")
def update_medarot(name: str, medarot: MedarotUpdate, session: SessionDep) -> Medarot:
    medarot = medarot_service.update_medarot(name, medarot, session)
    if medarot is None:
        raise HTTPException(status_code=404, detail="Medarot not found")
    return medarot
