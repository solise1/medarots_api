from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.m2core.medapart_legs import M2CoreLegs
from app.schemas.m2core.medapart_legs import M2CoreLegsCreate, M2CoreLegsUpdate
from app.services.m2core.internal_dependencies import (
    get_base_medapart,
    get_m2core_medarot,
)


async def get_many_legs(
    session: AsyncSession, offset: int, limit: int
) -> tuple[int, Sequence[M2CoreLegs]]:
    total = (await session.scalar(select(func.count()).select_from(M2CoreLegs))) or 0

    statement = select(M2CoreLegs).offset(offset).limit(limit)
    legs = (await session.scalars(statement)).all()

    return (total, legs)


async def get_legs(session: AsyncSession, id: int) -> M2CoreLegs | None:
    return await session.get(M2CoreLegs, id)


async def get_legs_with_detail(session: AsyncSession, id: int) -> M2CoreLegs | None:
    statement = (
        select(M2CoreLegs)
        .options(selectinload(M2CoreLegs.medapart))
        .where(M2CoreLegs.id == id)
    )

    return await session.scalar(statement)


async def create_legs(
    session: AsyncSession, legs_create: M2CoreLegsCreate
) -> M2CoreLegs:
    base_medapart = await get_base_medapart(session, legs_create)

    legs_create.medapart_id = base_medapart.id
    legs_create.name = None

    if legs_create.part_number is None:
        medarot = await get_m2core_medarot(session, legs_create)
        legs_create.part_number = medarot.model_number + "4"

    legs = M2CoreLegs(**legs_create.model_dump(exclude_none=True))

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
