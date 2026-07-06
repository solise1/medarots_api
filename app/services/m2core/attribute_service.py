from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.m2core.attribute import M2CoreAttribute
from app.schemas.m2core.attribute import M2CoreAttributeCreate, M2CoreAttributeUpdate
from app.services.m2core.internal_dependencies import get_base_attribute


async def get_attributes(
    session: AsyncSession, offset: int, limit: int
) -> tuple[int, Sequence[M2CoreAttribute]]:
    total = (
        await session.scalar(select(func.count()).select_from(M2CoreAttribute))
    ) or 0

    statement = select(M2CoreAttribute).offset(offset).limit(limit)
    attributes = (await session.scalars(statement)).all()

    return (total, attributes)


async def get_attribute(session: AsyncSession, id: int) -> M2CoreAttribute | None:
    return await session.get(M2CoreAttribute, id)


async def get_attribute_with_detail(
    session: AsyncSession, id: int
) -> M2CoreAttribute | None:
    statement = (
        select(M2CoreAttribute)
        .options(selectinload(M2CoreAttribute.attribute))
        .where(M2CoreAttribute.id == id)
    )

    return await session.scalar(statement)


async def create_attribute(
    session: AsyncSession, attribute_create: M2CoreAttributeCreate
) -> M2CoreAttribute:
    base_attribute = await get_base_attribute(session, attribute_create)

    attribute_create.attribute_id = base_attribute.id
    attribute_create.name = None

    attribute = M2CoreAttribute(**attribute_create.model_dump(exclude_none=True))

    session.add(attribute)
    await session.commit()
    await session.refresh(attribute)

    return attribute


async def update_attribute(
    session: AsyncSession, id: int, attribute_update: M2CoreAttributeUpdate
) -> M2CoreAttribute | None:
    attribute = await session.get(M2CoreAttribute, id)

    if attribute is None:
        return

    update_data = attribute_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(attribute, field, value)

    session.add(attribute)
    await session.commit()
    await session.refresh(attribute)

    return attribute


async def delete_attribute(session: AsyncSession, id: int) -> bool:
    attribute = await session.get(M2CoreAttribute, id)

    if attribute is None:
        return False

    await session.delete(attribute)
    await session.commit()

    return True
