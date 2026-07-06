from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.m2core.medapart_arm import M2CoreArm
from app.schemas.m2core.medapart_arm import M2CoreArmCreate, M2CoreArmUpdate
from app.services.m2core.internal_dependencies import (
    get_base_medapart,
    get_m2core_medarot,
)


async def get_arms(
    session: AsyncSession, offset: int, limit: int
) -> tuple[int, Sequence[M2CoreArm]]:
    total = (await session.scalar(select(func.count()).select_from(M2CoreArm))) or 0

    statement = select(M2CoreArm).offset(offset).limit(limit)
    arms = (await session.scalars(statement)).all()

    return (total, arms)


async def get_arm(session: AsyncSession, id: int) -> M2CoreArm | None:
    return await session.get(M2CoreArm, id)


async def get_arm_with_detail(session: AsyncSession, id: int) -> M2CoreArm | None:
    statement = (
        select(M2CoreArm)
        .options(selectinload(M2CoreArm.medapart))
        .where(M2CoreArm.id == id)
    )

    return await session.scalar(statement)


async def create_arm(session: AsyncSession, arm_create: M2CoreArmCreate) -> M2CoreArm:
    base_medapart = await get_base_medapart(session, arm_create)

    arm_create.medapart_id = base_medapart.id
    arm_create.name = None

    if arm_create.part_number is None:
        medarot = await get_m2core_medarot(session, arm_create)
        suffix = "3" if arm_create.left else "2"

        arm_create.part_number = medarot.model_number + suffix

    arm = M2CoreArm(**arm_create.model_dump(exclude_none=True))

    session.add(arm)
    await session.commit()
    await session.refresh(arm)

    return arm


async def update_arm(
    session: AsyncSession, id: int, arm_update: M2CoreArmUpdate
) -> M2CoreArm | None:
    arm = await session.get(M2CoreArm, id)

    if arm is None:
        return

    update_data = arm_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(arm, field, value)

    session.add(arm)
    await session.commit()
    await session.refresh(arm)

    return arm


async def delete_arm(session: AsyncSession, id: int) -> bool:
    arm = await session.get(M2CoreArm, id)

    if arm is None:
        return False

    await session.delete(arm)
    await session.commit()

    return True
