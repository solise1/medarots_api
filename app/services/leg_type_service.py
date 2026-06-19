from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.leg_type import LegType
from app.schemas.leg_type import LegTypeCreate, LegTypeUpdate


async def get_leg_types(
    session: AsyncSession, offset: int, limit: int
) -> tuple[int, Sequence[LegType]]:
    total = (await session.scalar(select(func.count()).select_from(LegType))) or 0

    statement = select(LegType).offset(offset).limit(limit)
    leg_types = (await session.scalars(statement)).all()

    return (total, leg_types)


async def get_leg_type(session: AsyncSession, id: int) -> LegType | None:
    return await session.get(LegType, id)


async def create_leg_type(
    session: AsyncSession, leg_type_create: LegTypeCreate
) -> LegType:
    leg_type = LegType(**leg_type_create.model_dump())

    session.add(leg_type)
    await session.commit()
    await session.refresh(leg_type)

    return leg_type


async def update_leg_type(
    session: AsyncSession, id: int, leg_type_update: LegTypeUpdate
) -> LegType | None:
    leg_type = await session.get(LegType, id)

    if leg_type is None:
        return

    update_data = leg_type_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(leg_type, field, value)

    session.add(leg_type)
    await session.commit()
    await session.refresh(leg_type)

    return leg_type


async def delete_leg_type(session: AsyncSession, id: int) -> bool:
    leg_type = await session.get(LegType, id)

    if leg_type is None:
        return False

    await session.delete(leg_type)
    await session.commit()

    return True
