from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.m2core.medapart_arm import M2CoreArm
from app.schemas.attribution import OriginalAttribution, ResponseWithAttribution
from app.schemas.m2core.medapart_arm import (
    M2CoreArmCreate,
    M2CoreArmData,
    M2CoreArmDetail,
    M2CoreArmPaginatedList,
    M2CoreArmRead,
    M2CoreArmUpdate,
)
from app.schemas.medapart import MedapartRead
from app.services.m2core import medapart_arm_service
from app.services.m2core.internal_dependencies import DependencyNotFoundError

router = APIRouter(prefix="/api/v1/m2core", tags=["m2core_medapart_arms"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


@router.get("/medaparts/arms")
async def read_arms(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> ResponseWithAttribution[M2CoreArmPaginatedList]:
    total, arms = await medapart_arm_service.get_arms(session, offset, limit)
    has_more = offset + len(arms) < total

    paginated_list = M2CoreArmPaginatedList(
        m2core_arms=[M2CoreArmRead.model_validate(arm) for arm in arms],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )
    attribution = get_attribution()
    return ResponseWithAttribution(data=paginated_list, attributions=[attribution])


@router.get("/medaparts/arms/{id}")
async def read_arm(
    id: int, session: SessionDep, detail: bool = False
) -> ResponseWithAttribution[M2CoreArmRead | M2CoreArmDetail]:
    if detail:
        arm = await read_arm_detail(id, session)
    else:
        arm = await read_arm_lean(id, session)

    if arm is None:
        raise HTTPException(status_code=404, detail="M2CoreArm not found")

    attribution = get_attribution()
    return ResponseWithAttribution(data=arm, attributions=[attribution])


@router.post("/medaparts/arms", response_model=M2CoreArmRead, status_code=201)
async def create_arm(
    arm_create: M2CoreArmCreate, session: SessionDep, _: ValidateWriteKey
) -> M2CoreArm:
    try:
        return await medapart_arm_service.create_arm(session, arm_create)
    except DependencyNotFoundError:
        raise HTTPException(
            status_code=404, detail="Medarot not found with the id or name provided"
        )


@router.patch("/medaparts/arms/{id}", response_model=M2CoreArmRead)
async def update_arm(
    id: int,
    arm_update: M2CoreArmUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> M2CoreArm:
    arm = await medapart_arm_service.update_arm(session, id, arm_update)

    if arm is None:
        raise HTTPException(status_code=404, detail="M2CoreArm not found")

    return arm


@router.delete("/medaparts/arms/{id}", status_code=204)
async def delete_arm(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await medapart_arm_service.delete_arm(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="M2CoreArm not found")


# Helpers
def get_attribution():
    return OriginalAttribution()


async def read_arm_detail(id: int, session: SessionDep) -> M2CoreArmDetail | None:
    arm = await medapart_arm_service.get_arm_with_detail(session, id)

    if arm is None:
        return

    m2core = M2CoreArmData.model_validate(arm)
    general = MedapartRead.model_validate(arm.medapart)

    return M2CoreArmDetail(m2core_arm_data=m2core, general_medapart_data=general)


async def read_arm_lean(id: int, session: SessionDep) -> M2CoreArmRead | None:
    arm = await medapart_arm_service.get_arm(session, id)

    if arm is None:
        return

    return M2CoreArmRead.model_validate(arm)
