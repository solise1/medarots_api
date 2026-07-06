from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.m2core.medapart_head import M2CoreHead
from app.schemas.m2core.medapart_head import M2CoreHeadCreate, M2CoreHeadUpdate
from app.services.m2core.internal_dependencies import (
    get_base_medapart,
    get_m2core_medarot,
)


async def get_heads(
    session: AsyncSession, offset: int, limit: int
) -> tuple[int, Sequence[M2CoreHead]]:
    total = (await session.scalar(select(func.count()).select_from(M2CoreHead))) or 0

    statement = select(M2CoreHead).offset(offset).limit(limit)
    heads = (await session.scalars(statement)).all()

    return (total, heads)


async def get_head(session: AsyncSession, id: int) -> M2CoreHead | None:
    return await session.get(M2CoreHead, id)


async def get_head_with_detail(session: AsyncSession, id: int) -> M2CoreHead | None:
    statement = (
        select(M2CoreHead)
        .options(selectinload(M2CoreHead.medapart))
        .where(M2CoreHead.id == id)
    )

    return await session.scalar(statement)


async def create_head(
    session: AsyncSession, head_create: M2CoreHeadCreate
) -> M2CoreHead:
    base_medapart = await get_base_medapart(session, head_create)

    head_create.medapart_id = base_medapart.id
    head_create.name = None

    if head_create.part_number is None:
        medarot = await get_m2core_medarot(session, head_create)
        head_create.part_number = medarot.model_number + "1"

    head = M2CoreHead(**head_create.model_dump(exclude_none=True))

    session.add(head)
    await session.commit()
    await session.refresh(head)

    return head


async def update_head(
    session: AsyncSession, id: int, head_update: M2CoreHeadUpdate
) -> M2CoreHead | None:
    head = await session.get(M2CoreHead, id)

    if head is None:
        return

    update_data = head_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(head, field, value)

    session.add(head)
    await session.commit()
    await session.refresh(head)

    return head


async def delete_head(session: AsyncSession, id: int) -> bool:
    head = await session.get(M2CoreHead, id)

    if head is None:
        return False

    await session.delete(head)
    await session.commit()

    return True
