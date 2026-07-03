from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.m2core.action import M2CoreAction
from app.schemas.action import ActionRead
from app.schemas.attribution import MedapediaAttribution, ResponseWithAttribution
from app.schemas.m2core.action import (
    M2CoreActionCreate,
    M2CoreActionData,
    M2CoreActionDetail,
    M2CoreActionPaginatedList,
    M2CoreActionRead,
    M2CoreActionUpdate,
)
from app.services.m2core import action_service
from app.services.m2core.internal_dependencies import DependencyNotFoundError

router = APIRouter(prefix="/api/v1/m2core", tags=["m2core_actions"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


@router.get("/actions")
async def read_actions(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> ResponseWithAttribution[M2CoreActionPaginatedList]:
    total, actions = await action_service.get_actions(session, offset, limit)
    has_more = offset + len(actions) < total

    paginated_list = M2CoreActionPaginatedList(
        m2core_actions=[M2CoreActionRead.model_validate(action) for action in actions],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )
    attribution, notes = get_attribution_with_notes()

    return ResponseWithAttribution(
        data=paginated_list, attributions=[attribution], attribution_notes=notes
    )


@router.get("/actions/{id}")
async def read_action(
    id: int, session: SessionDep, detail: bool = False
) -> ResponseWithAttribution[M2CoreActionRead | M2CoreActionDetail]:
    if detail:
        action = await read_action_detail(id, session)
    else:
        action = await read_action_lean(id, session)

    if action is None:
        raise HTTPException(status_code=404, detail="M2CoreAction not found")

    attribution, notes = get_attribution_with_notes()

    return ResponseWithAttribution(
        data=action, attributions=[attribution], attribution_notes=notes
    )


@router.post("/actions", response_model=M2CoreActionRead, status_code=201)
async def create_action(
    action_create: M2CoreActionCreate, session: SessionDep, _: ValidateWriteKey
) -> M2CoreAction:
    try:
        return await action_service.create_action(session, action_create)
    except DependencyNotFoundError:
        raise HTTPException(
            status_code=404, detail="Action not found with the id or name provided"
        )


@router.patch("/actions/{id}", response_model=M2CoreActionRead)
async def update_action(
    id: int,
    action_update: M2CoreActionUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> M2CoreAction:
    action = await action_service.update_action(session, id, action_update)

    if action is None:
        raise HTTPException(status_code=404, detail="M2CoreAction not found")

    return action


@router.delete("/actions/{id}", status_code=204)
async def delete_action(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await action_service.delete_action(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="M2CoreAction not found")


# Helpers
def get_attribution_with_notes() -> tuple[MedapediaAttribution, str]:
    attribution = MedapediaAttribution(
        source_url="https://medarot.meowcorp.us/wiki/Actions_in_Medarot_2_Core"
    )

    notes = "Replaced Burn -> Flow, reworded some effects"

    return (attribution, notes)


async def read_action_detail(id: int, session: SessionDep) -> M2CoreActionDetail | None:
    action = await action_service.get_action_with_detail(session, id)

    if action is None:
        return

    m2core = M2CoreActionData.model_validate(action)
    general = ActionRead.model_validate(action.action)

    return M2CoreActionDetail(m2core_action_data=m2core, general_action_data=general)


async def read_action_lean(id: int, session: SessionDep) -> M2CoreActionRead | None:
    action = await action_service.get_action(session, id)

    if action is None:
        return

    return M2CoreActionRead.model_validate(action)
