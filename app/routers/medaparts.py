from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.medapart import Medapart
from app.schemas.attribution import (
    Attribution,
    MedapediaAttribution,
    ResponseWithAttribution,
)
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


@router.get("/medaparts")
async def read_medaparts(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> ResponseWithAttribution[MedapartPaginatedList]:
    total, medaparts = await medapart_service.get_medaparts(session, offset, limit)
    has_more = offset + len(medaparts) < total

    medapart_list: list[MedapartRead] = []
    attributions: list[Attribution] = []
    for medapart in medaparts:
        medapart_list.append(MedapartRead.model_validate(medapart))
        attributions.append(build_attribution_from_medapart(medapart))

    data = MedapartPaginatedList(
        medaparts=medapart_list,
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )

    return ResponseWithAttribution(data=data, attributions=attributions)


@router.get("/medaparts/{id}")
async def read_medapart(
    id: int, session: SessionDep
) -> ResponseWithAttribution[MedapartRead]:
    medapart = await medapart_service.get_medapart(session, id)

    if medapart is None:
        raise HTTPException(status_code=404, detail="Medapart not found")

    attribution = build_attribution_from_medapart(medapart)

    return ResponseWithAttribution(
        data=MedapartRead.model_validate(medapart), attributions=[attribution]
    )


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


def build_attribution_from_medapart(medapart: Medapart):
    medarot_name = medapart.medarot.name
    page = medarot_name.replace(" ", "_")

    if medarot_name == "Metabee":
        page += "_(KBT-1)"
    elif medarot_name == "Rokusho":
        page += "_(KWG-1)"

    source_url = f"https://medarot.meowcorp.us/wiki/{page}"
    return MedapediaAttribution(source_url=source_url)
