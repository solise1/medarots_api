from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.m2core.medarot import M2CoreMedarot
from app.schemas.m2core.medarot import M2CoreMedarotCreate, M2CoreMedarotUpdate
from app.services.m2core.internal_dependencies import get_base_medarot


async def get_medarots(
    session: AsyncSession, offset: int, limit: int
) -> tuple[int, Sequence[M2CoreMedarot]]:
    total = (await session.scalar(select(func.count()).select_from(M2CoreMedarot))) or 0

    statement = select(M2CoreMedarot).offset(offset).limit(limit)
    medarots = (await session.scalars(statement)).all()

    return (total, medarots)


async def get_medarot(session: AsyncSession, id: int) -> M2CoreMedarot | None:
    return await session.get(M2CoreMedarot, id)


async def get_medarot_with_detail(
    session: AsyncSession, id: int
) -> M2CoreMedarot | None:
    statement = (
        select(M2CoreMedarot)
        .options(selectinload(M2CoreMedarot.medarot))
        .where(M2CoreMedarot.id == id)
    )

    return await session.scalar(statement)


async def create_medarot(
    session: AsyncSession, medarot_create: M2CoreMedarotCreate
) -> M2CoreMedarot:
    base_medarot = await get_base_medarot(session, medarot_create)

    medarot_create.medarot_id = base_medarot.id
    medarot_create.name = None

    medarot = M2CoreMedarot(**medarot_create.model_dump(exclude_none=True))

    session.add(medarot)
    await session.commit()
    await session.refresh(medarot)

    return medarot


async def update_medarot(
    session: AsyncSession, id: int, medarot_update: M2CoreMedarotUpdate
) -> M2CoreMedarot | None:
    medarot = await session.get(M2CoreMedarot, id)

    if medarot is None:
        return

    update_data = medarot_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(medarot, field, value)

    session.add(medarot)
    await session.commit()
    await session.refresh(medarot)

    return medarot


async def delete_medarot(session: AsyncSession, id: int) -> bool:
    medarot = await session.get(M2CoreMedarot, id)

    if medarot is None:
        return False

    await session.delete(medarot)
    await session.commit()

    return True
