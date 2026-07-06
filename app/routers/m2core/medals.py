from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.m2core.medal import M2CoreMedal
from app.schemas.attribution import MedapediaAttribution, ResponseWithAttribution
from app.schemas.m2core.medal import (
    M2CoreMedalCreate,
    M2CoreMedalData,
    M2CoreMedalDetail,
    M2CoreMedalPaginatedList,
    M2CoreMedalRead,
    M2CoreMedalUpdate,
)
from app.schemas.medal import MedalRead
from app.services.m2core import medal_service
from app.services.m2core.internal_dependencies import DependencyNotFoundError

router = APIRouter(prefix="/api/v1/m2core", tags=["m2core_medals"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


@router.get("/medals")
async def read_medals(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> ResponseWithAttribution[M2CoreMedalPaginatedList]:
    total, medals = await medal_service.get_medals(session, offset, limit)
    has_more = offset + len(medals) < total

    paginated_list = M2CoreMedalPaginatedList(
        m2core_medals=[M2CoreMedalRead.model_validate(medal) for medal in medals],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )
    attribution = get_attribution()
    return ResponseWithAttribution(data=paginated_list, attributions=[attribution])


@router.get("/medals/{id}")
async def read_medal(
    id: int, session: SessionDep, detail: bool = False
) -> ResponseWithAttribution[M2CoreMedalRead | M2CoreMedalDetail]:
    if detail:
        medal = await read_medal_detail(id, session)
    else:
        medal = await read_medal_lean(id, session)

    if medal is None:
        raise HTTPException(status_code=404, detail="M2CoreMedal not found")

    attribution = get_attribution()
    return ResponseWithAttribution(data=medal, attributions=[attribution])


@router.post("/medals", response_model=M2CoreMedalRead, status_code=201)
async def create_medal(
    medal_create: M2CoreMedalCreate, session: SessionDep, _: ValidateWriteKey
) -> M2CoreMedal:
    try:
        return await medal_service.create_medal(session, medal_create)
    except DependencyNotFoundError:
        raise HTTPException(
            status_code=404, detail="Medal not found with the id or name provided"
        )


@router.patch("/medals/{id}", response_model=M2CoreMedalRead)
async def update_medal(
    id: int,
    medal_update: M2CoreMedalUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> M2CoreMedal:
    medal = await medal_service.update_medal(session, id, medal_update)

    if medal is None:
        raise HTTPException(status_code=404, detail="M2CoreMedal not found")

    return medal


@router.delete("/medals/{id}", status_code=204)
async def delete_medal(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await medal_service.delete_medal(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="M2CoreMedal not found")


# Helpers
async def read_medal_detail(id: int, session: SessionDep) -> M2CoreMedalDetail | None:
    medal = await medal_service.get_medal_with_detail(session, id)

    if medal is None:
        return

    m2core = M2CoreMedalData.model_validate(medal)
    general = MedalRead.model_validate(medal.medal)

    return M2CoreMedalDetail(m2core_medal_data=m2core, general_medal_data=general)


async def read_medal_lean(id: int, session: SessionDep) -> M2CoreMedalRead | None:
    medal = await medal_service.get_medal(session, id)

    if medal is None:
        return

    return M2CoreMedalRead.model_validate(medal)


def get_attribution() -> MedapediaAttribution:
    return MedapediaAttribution(
        source_url="https://medarot.meowcorp.us/wiki/Medals_in_Medarot_2_Core"
    )
