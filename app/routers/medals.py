from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.medal import Medal
from app.schemas.attribution import MedapediaAttribution, ResponseWithAttribution
from app.schemas.medal import MedalCreate, MedalPaginatedList, MedalRead, MedalUpdate
from app.services import medal_service

router = APIRouter(prefix="/api/v1", tags=["medals"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


@router.get("/medals")
async def read_medals(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> ResponseWithAttribution[MedalPaginatedList]:
    total, medals = await medal_service.get_medals(session, offset, limit)
    has_more = offset + len(medals) < total

    paginated_list = MedalPaginatedList(
        medals=[MedalRead.model_validate(medal) for medal in medals],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )
    attribution = get_attribution()

    return ResponseWithAttribution(data=paginated_list, attributions=[attribution])


@router.get("/medals/{id}")
async def read_medal(
    id: int, session: SessionDep
) -> ResponseWithAttribution[MedalRead]:
    medal = await medal_service.get_medal(session, id)

    if medal is None:
        raise HTTPException(status_code=404, detail="Medal not found")

    attribution = get_attribution()

    return ResponseWithAttribution(
        data=MedalRead.model_validate(medal), attributions=[attribution]
    )


@router.post("/medals", response_model=MedalRead, status_code=201)
async def create_medal(
    medal_create: MedalCreate, session: SessionDep, _: ValidateWriteKey
) -> Medal:
    return await medal_service.create_medal(session, medal_create)


@router.patch("/medals/{id}", response_model=MedalRead)
async def update_medal(
    id: int,
    medal_update: MedalUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> Medal:
    medal = await medal_service.update_medal(session, id, medal_update)

    if medal is None:
        raise HTTPException(status_code=404, detail="Medal not found")

    return medal


@router.delete("/medals/{id}", status_code=204)
async def delete_medal(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await medal_service.delete_medal(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="Medal not found")


def get_attribution():
    attribution = MedapediaAttribution(
        source_url="https://medarot.meowcorp.us/wiki/Medals_in_Medarot_2_Core"
    )
    return attribution
