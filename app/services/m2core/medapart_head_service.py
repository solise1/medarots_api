from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.m2core.medapart_head import M2CoreHead
from app.schemas.m2core.medapart_head import M2CoreHeadCreate, M2CoreHeadUpdate


async def get_heads(
    session: AsyncSession, offset: int, limit: int
) -> Sequence[M2CoreHead]:
    statement = select(M2CoreHead).offset(offset).limit(limit)
    return (await session.scalars(statement)).all()


async def get_head(session: AsyncSession, id: int) -> M2CoreHead | None:
    return await session.get(M2CoreHead, id)


async def get_head_with_detail(session: AsyncSession, id: int) -> M2CoreHead | None:
    statement = (
        select(M2CoreHead)
        .options(selectinload(M2CoreHead.medapart))
        .options(selectinload(M2CoreHead.attribute))
        .options(selectinload(M2CoreHead.m2core_medarot))
        .options(selectinload(M2CoreHead.m2core_action))
        .options(selectinload(M2CoreHead.m2core_skill))
        .where(M2CoreHead.id == id)
    )

    return await session.scalar(statement)


async def create_head(
    session: AsyncSession, head_create: M2CoreHeadCreate
) -> M2CoreHead:
    head = M2CoreHead(**head_create.model_dump())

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
