from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.m2core.leg_type import M2CoreLegType
from app.schemas.m2core.leg_type import M2CoreLegTypeCreate, M2CoreLegTypeUpdate
from app.services.m2core.internal_dependencies import get_base_leg_type


async def get_leg_types(
    session: AsyncSession, offset: int, limit: int
) -> tuple[int, Sequence[M2CoreLegType]]:
    total = (await session.scalar(select(func.count()).select_from(M2CoreLegType))) or 0

    statement = select(M2CoreLegType).offset(offset).limit(limit)
    leg_types = (await session.scalars(statement)).all()

    return (total, leg_types)


async def get_leg_type(session: AsyncSession, id: int) -> M2CoreLegType | None:
    return await session.get(M2CoreLegType, id)


async def get_leg_type_with_detail(
    session: AsyncSession, id: int
) -> M2CoreLegType | None:
    statement = (
        select(M2CoreLegType)
        .options(selectinload(M2CoreLegType.leg_type))
        .where(M2CoreLegType.id == id)
    )

    return await session.scalar(statement)


async def create_leg_type(
    session: AsyncSession, leg_type_create: M2CoreLegTypeCreate
) -> M2CoreLegType:
    base_leg_type = await get_base_leg_type(session, leg_type_create)

    leg_type_create.leg_type_id = base_leg_type.id
    leg_type_create.name = None

    leg_type = M2CoreLegType(**leg_type_create.model_dump(exclude_none=True))

    session.add(leg_type)
    await session.commit()
    await session.refresh(leg_type)

    return leg_type


async def update_leg_type(
    session: AsyncSession, id: int, leg_type_update: M2CoreLegTypeUpdate
) -> M2CoreLegType | None:
    leg_type = await session.get(M2CoreLegType, id)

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
    leg_type = await session.get(M2CoreLegType, id)

    if leg_type is None:
        return False

    await session.delete(leg_type)
    await session.commit()

    return True
