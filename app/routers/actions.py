from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.action import Action
from app.schemas.action import (
    ActionCreate,
    ActionPaginatedList,
    ActionRead,
    ActionUpdate,
)
from app.services import action_service

router = APIRouter(prefix="/api/v1", tags=["actions"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


@router.get("/actions", response_model=ActionPaginatedList)
async def read_actions(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> ActionPaginatedList:
    total, actions = await action_service.get_actions(session, offset, limit)
    has_more = offset + len(actions) < total

    return ActionPaginatedList(
        actions=[ActionRead.model_validate(action) for action in actions],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )


@router.get("/actions/{id}", response_model=ActionRead)
async def read_action(id: int, session: SessionDep) -> Action:
    action = await action_service.get_action(session, id)

    if action is None:
        raise HTTPException(status_code=404, detail="Action not found")

    return action


@router.post("/actions", response_model=ActionRead, status_code=201)
async def create_action(
    action_create: ActionCreate, session: SessionDep, _: ValidateWriteKey
) -> Action:
    return await action_service.create_action(session, action_create)


@router.patch("/actions/{id}", response_model=ActionRead)
async def update_action(
    id: int,
    action_update: ActionUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> Action:
    action = await action_service.update_action(session, id, action_update)

    if action is None:
        raise HTTPException(status_code=404, detail="Action not found")

    return action


@router.delete("/actions/{id}", status_code=204)
async def delete_action(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await action_service.delete_action(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="Action not found")
