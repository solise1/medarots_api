from typing import Annotated, Sequence

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel.ext.asyncio.session import AsyncSession

from app.db.session import get_session
from app.models.medal import Medal
from app.services import medarot_service

router = APIRouter(prefix="/2core", tags=["Medarot 2 Core", "Medals"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]


@router.get("/medarots/", response_model=list[MedarotList])
async def read_medarots(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=120)] = 10,
) -> Sequence[Medal]:
    return await medarot_service.get_medarots(session, offset, limit)


@router.get("/medarots/{model_number}")
async def read_medarot(model_number: str, session: SessionDep) -> Medarot:
    medarot = await medarot_service.get_medarot(model_number, session)
    if medarot is None:
        raise HTTPException(status_code=404, detail="Medarot not found")
    return medarot
