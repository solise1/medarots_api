from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.medarot import Medarot
from app.schemas.medarot import MedarotCreate, MedarotUpdate


async def get_medarots(
    session: AsyncSession, offset: int, limit: int
) -> tuple[int, Sequence[Medarot]]:
    total = (await session.scalar(select(func.count()).select_from(Medarot))) or 0

    statement = select(Medarot).offset(offset).limit(limit)
    medarots = (await session.scalars(statement)).all()

    return (total, medarots)


async def get_medarot(session: AsyncSession, id: int) -> Medarot | None:
    return await session.get(Medarot, id)


async def create_medarot(
    session: AsyncSession, medarot_create: MedarotCreate
) -> Medarot:
    medarot = Medarot(**medarot_create.model_dump())

    session.add(medarot)
    await session.commit()
    await session.refresh(medarot)

    return medarot


async def update_medarot(
    session: AsyncSession, id: int, medarot_update: MedarotUpdate
) -> Medarot | None:
    medarot = await session.get(Medarot, id)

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
    medarot = await session.get(Medarot, id)

    if medarot is None:
        return False

    await session.delete(medarot)
    await session.commit()

    return True
