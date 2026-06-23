from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.action import Action
from app.schemas.action import ActionCreate, ActionUpdate


async def get_actions(
    session: AsyncSession, offset: int, limit: int
) -> tuple[int, Sequence[Action]]:
    total = (await session.scalar(select(func.count()).select_from(Action))) or 0

    statement = select(Action).offset(offset).limit(limit)
    actions = (await session.scalars(statement)).all()

    return (total, actions)


async def get_action(session: AsyncSession, id: int) -> Action | None:
    return await session.get(Action, id)


async def create_action(session: AsyncSession, action_create: ActionCreate) -> Action:
    action = Action(**action_create.model_dump())

    session.add(action)
    await session.commit()
    await session.refresh(action)

    return action


async def update_action(
    session: AsyncSession, id: int, action_update: ActionUpdate
) -> Action | None:
    action = await session.get(Action, id)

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
    action = await session.get(Action, id)

    if action is None:
        return False

    await session.delete(action)
    await session.commit()

    return True
