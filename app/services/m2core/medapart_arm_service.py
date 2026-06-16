from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.m2core.medapart_arm import M2CoreArm
from app.schemas.m2core.medapart_arm import M2CoreArmCreate, M2CoreArmUpdate


async def get_arms(
    session: AsyncSession, offset: int, limit: int
) -> Sequence[M2CoreArm]:
    statement = select(M2CoreArm).offset(offset).limit(limit)
    return (await session.scalars(statement)).all()


async def get_arm(session: AsyncSession, id: int) -> M2CoreArm | None:
    return await session.get(M2CoreArm, id)


async def get_arm_with_detail(session: AsyncSession, id: int) -> M2CoreArm | None:
    statement = (
        select(M2CoreArm)
        .options(selectinload(M2CoreArm.medapart))
        .options(selectinload(M2CoreArm.attribute))
        .options(selectinload(M2CoreArm.m2core_medarot))
        .options(selectinload(M2CoreArm.m2core_action))
        .options(selectinload(M2CoreArm.m2core_skill))
        .where(M2CoreArm.id == id)
    )

    return await session.scalar(statement)


async def create_arm(session: AsyncSession, arm_create: M2CoreArmCreate) -> M2CoreArm:
    arm = M2CoreArm(**arm_create.model_dump())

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
