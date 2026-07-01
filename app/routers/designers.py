from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.designer import Designer
from app.schemas.attribution import MedapediaAttribution, ResponseWithAttribution
from app.schemas.designer import (
    DesignerCreate,
    DesignerPaginatedList,
    DesignerRead,
    DesignerUpdate,
)
from app.services import designer_service

router = APIRouter(prefix="/api/v1", tags=["designers"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


@router.get("/designers")
async def read_designers(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> ResponseWithAttribution[DesignerPaginatedList]:
    total, designers = await designer_service.get_designers(session, offset, limit)
    has_more = offset + len(designers) < total

    paginated_list = DesignerPaginatedList(
        designers=[DesignerRead.model_validate(designer) for designer in designers],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )

    attribution = get_attribution()

    return ResponseWithAttribution(data=paginated_list, attributions=[attribution])


@router.get("/designers/{id}")
async def read_designer(
    id: int, session: SessionDep
) -> ResponseWithAttribution[DesignerRead]:
    designer = await designer_service.get_designer(session, id)

    if designer is None:
        raise HTTPException(status_code=404, detail="Designer not found")

    attribution = get_attribution()

    return ResponseWithAttribution(
        data=DesignerRead.model_validate(designer), attributions=[attribution]
    )


@router.post("/designers", response_model=DesignerRead, status_code=201)
async def create_designer(
    designer_create: DesignerCreate, session: SessionDep, _: ValidateWriteKey
) -> Designer:
    return await designer_service.create_designer(session, designer_create)


@router.patch("/designers/{id}", response_model=DesignerRead)
async def update_designer(
    id: int,
    designer_update: DesignerUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> Designer:
    designer = await designer_service.update_designer(session, id, designer_update)

    if designer is None:
        raise HTTPException(status_code=404, detail="Designer not found")

    return designer


@router.delete("/designers/{id}", status_code=204)
async def delete_designer(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await designer_service.delete_designer(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="Designer not found")


def get_attribution() -> MedapediaAttribution:
    medapedia_attribution = MedapediaAttribution(
        source_url="https://medarot.meowcorp.us/wiki/Rin_Horuma"
    )

    return medapedia_attribution
