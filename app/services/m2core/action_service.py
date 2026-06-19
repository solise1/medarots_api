from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.m2core.action import M2CoreAction
from app.schemas.m2core.action import M2CoreActionCreate, M2CoreActionUpdate
from app.services.m2core.internal_dependencies import get_base_action


async def get_actions(
    session: AsyncSession, offset: int, limit: int
) -> tuple[int, Sequence[M2CoreAction]]:
    total = (await session.scalar(select(func.count()).select_from(M2CoreAction))) or 0

    statement = select(M2CoreAction).offset(offset).limit(limit)
    actions = (await session.scalars(statement)).all()

    return (total, actions)


async def get_action(session: AsyncSession, id: int) -> M2CoreAction | None:
    return await session.get(M2CoreAction, id)


async def get_action_with_detail(session: AsyncSession, id: int) -> M2CoreAction | None:
    statement = (
        select(M2CoreAction)
        .options(selectinload(M2CoreAction.action))
        .where(M2CoreAction.id == id)
    )

    return await session.scalar(statement)


async def create_action(
    session: AsyncSession, action_create: M2CoreActionCreate
) -> M2CoreAction:
    base_action = await get_base_action(session, action_create)

    action_create.action_id = base_action.id
    action_create.name = None

    action = M2CoreAction(**action_create.model_dump(exclude_none=True))

    session.add(action)
    await session.commit()
    await session.refresh(action)

    return action


async def update_action(
    session: AsyncSession, id: int, action_update: M2CoreActionUpdate
) -> M2CoreAction | None:
    action = await session.get(M2CoreAction, id)

    if action is None:
        return

    update_data = action_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(action, field, value)

    session.add(action)
    await session.commit()
    await session.refresh(action)

    return action


async def delete_action(session: AsyncSession, id: int) -> bool:
    action = await session.get(M2CoreAction, id)

    if action is None:
        return False

    await session.delete(action)
    await session.commit()

    return True
