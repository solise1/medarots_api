from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.medarot import Medarot
from app.schemas.medarot import MedarotCreate, MedarotUpdate


async def get_medarots(
    session: AsyncSession, offset: int, limit: int
) -> Sequence[Medarot]:
    statement = select(Medarot).offset(offset).limit(limit)
    return (await session.scalars(statement)).all()


async def get_medarot(id: int, session: AsyncSession) -> Medarot | None:
    return await session.get(Medarot, id)


async def create_medarot(
    medarot_create: MedarotCreate, session: AsyncSession
) -> Medarot:
    medarot = Medarot(**medarot_create.model_dump())

    session.add(medarot)
    await session.commit()
    await session.refresh(medarot)

    return medarot


async def update_medarot(
    id: int, medarot_update: MedarotUpdate, session: AsyncSession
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


async def delete_medarot(id: int, session: AsyncSession) -> bool:
    medarot = await session.get(Medarot, id)

    if medarot:
        await session.delete(medarot)
        await session.commit()
        return True

    return False
