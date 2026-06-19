from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.m2core.medal import M2CoreMedal
from app.schemas.m2core.medal import M2CoreMedalCreate, M2CoreMedalUpdate
from app.services.m2core.internal_dependencies import get_base_medal


async def get_medals(
    session: AsyncSession, offset: int, limit: int
) -> tuple[int, Sequence[M2CoreMedal]]:
    total = (await session.scalar(select(func.count()).select_from(M2CoreMedal))) or 0

    statement = select(M2CoreMedal).offset(offset).limit(limit)
    medals = (await session.scalars(statement)).all()

    return (total, medals)


async def get_medal(session: AsyncSession, id: int) -> M2CoreMedal | None:
    return await session.get(M2CoreMedal, id)


async def get_medal_with_detail(session: AsyncSession, id: int) -> M2CoreMedal | None:
    statement = (
        select(M2CoreMedal)
        .options(selectinload(M2CoreMedal.medal))
        .where(M2CoreMedal.id == id)
    )

    return await session.scalar(statement)


async def create_medal(
    session: AsyncSession, medal_create: M2CoreMedalCreate
) -> M2CoreMedal:
    base_medal = await get_base_medal(session, medal_create)

    medal_create.medal_id = base_medal.id
    medal_create.name = None

    medal = M2CoreMedal(**medal_create.model_dump(exclude_none=True))

    session.add(medal)
    await session.commit()
    await session.refresh(medal)

    return medal


async def update_medal(
    session: AsyncSession, id: int, medal_update: M2CoreMedalUpdate
) -> M2CoreMedal | None:
    medal = await session.get(M2CoreMedal, id)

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
    medal = await session.get(M2CoreMedal, id)

    if medal is None:
        return False

    await session.delete(medal)
    await session.commit()

    return True
