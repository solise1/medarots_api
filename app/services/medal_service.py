from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.medal import Medal
from app.schemas.medal import MedalCreate, MedalUpdate


async def get_medals(session: AsyncSession, offset: int, limit: int) -> Sequence[Medal]:
    statement = select(Medal).offset(offset).limit(limit)
    return (await session.scalars(statement)).all()


async def get_medal(session: AsyncSession, id: int) -> Medal | None:
    return await session.get(Medal, id)


async def create_medal(session: AsyncSession, medal_create: MedalCreate) -> Medal:
    medal = Medal(**medal_create.model_dump())

    session.add(medal)
    await session.commit()
    await session.refresh(medal)

    return medal


async def update_medal(
    session: AsyncSession, id: int, medal_update: MedalUpdate
) -> Medal | None:
    medal = await session.get(Medal, id)

    if medal is None:
        return

    update_data = medal_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(medal, field, value)

    session.add(medal)
    await session.commit()
    await session.refresh(medal)

    return medal


async def delete_medal(session: AsyncSession, id: int) -> bool:
    medal = await session.get(Medal, id)

    if medal is None:
        return False

    await session.delete(medal)
    await session.commit()

    return True
