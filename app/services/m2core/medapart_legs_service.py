from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.m2core.medapart_legs import M2CoreLegs
from app.schemas.m2core.medapart_legs import M2CoreLegsCreate, M2CoreLegsUpdate


async def get_legss(
    session: AsyncSession, offset: int, limit: int
) -> Sequence[M2CoreLegs]:
    statement = select(M2CoreLegs).offset(offset).limit(limit)
    return (await session.scalars(statement)).all()


async def get_legs(session: AsyncSession, id: int) -> M2CoreLegs | None:
    return await session.get(M2CoreLegs, id)


async def get_legs_with_detail(session: AsyncSession, id: int) -> M2CoreLegs | None:
    statement = (
        select(M2CoreLegs)
        .options(selectinload(M2CoreLegs.medapart))
        .options(selectinload(M2CoreLegs.attribute))
        .options(selectinload(M2CoreLegs.m2core_medarot))
        .options(selectinload(M2CoreLegs.m2core_leg_type))
        .where(M2CoreLegs.id == id)
    )

    return await session.scalar(statement)


async def create_legs(
    session: AsyncSession, legs_create: M2CoreLegsCreate
) -> M2CoreLegs:
    legs = M2CoreLegs(**legs_create.model_dump())

    session.add(legs)
    await session.commit()
    await session.refresh(legs)

    return legs


async def update_legs(
    session: AsyncSession, id: int, legs_update: M2CoreLegsUpdate
) -> M2CoreLegs | None:
    legs = await session.get(M2CoreLegs, id)

    if legs is None:
        return

    update_data = legs_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(legs, field, value)

    session.add(legs)
    await session.commit()
    await session.refresh(legs)

    return legs


async def delete_legs(session: AsyncSession, id: int) -> bool:
    legs = await session.get(M2CoreLegs, id)

    if legs is None:
        return False

    await session.delete(legs)
    await session.commit()

    return True
