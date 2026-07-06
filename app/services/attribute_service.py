from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.attribute import Attribute
from app.schemas.attribute import AttributeCreate, AttributeUpdate


async def get_attributes(
    session: AsyncSession, offset: int, limit: int
) -> tuple[int, Sequence[Attribute]]:
    total = (await session.scalar(select(func.count()).select_from(Attribute))) or 0

    statement = select(Attribute).offset(offset).limit(limit)
    attributes = (await session.scalars(statement)).all()

    return (total, attributes)


async def get_attribute(session: AsyncSession, id: int) -> Attribute | None:
    return await session.get(Attribute, id)


async def create_attribute(
    session: AsyncSession, attribute_create: AttributeCreate
) -> Attribute:
    attribute = Attribute(**attribute_create.model_dump())

    session.add(attribute)
    await session.commit()
    await session.refresh(attribute)

    return attribute


async def update_attribute(
    session: AsyncSession, id: int, attribute_update: AttributeUpdate
) -> Attribute | None:
    attribute = await session.get(Attribute, id)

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
    attribute = await session.get(Attribute, id)

    if attribute is None:
        return False

    await session.delete(attribute)
    await session.commit()

    return True
