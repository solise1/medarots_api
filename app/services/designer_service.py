from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.designer import Designer
from app.schemas.designer import DesignerCreate, DesignerUpdate


async def get_designers(
    session: AsyncSession, offset: int, limit: int
) -> tuple[int, Sequence[Designer]]:
    total = (await session.scalar(select(func.count()).select_from(Designer))) or 0

    statement = select(Designer).offset(offset).limit(limit)
    designers = (await session.scalars(statement)).all()

    return (total, designers)


async def get_designer(session: AsyncSession, id: int) -> Designer | None:
    return await session.get(Designer, id)


async def create_designer(
    session: AsyncSession, designer_create: DesignerCreate
) -> Designer:
    designer = Designer(**designer_create.model_dump())

    session.add(designer)
    await session.commit()
    await session.refresh(designer)

    return designer


async def update_designer(
    session: AsyncSession, id: int, designer_update: DesignerUpdate
) -> Designer | None:
    designer = await session.get(Designer, id)

    if designer is None:
        return

    update_data = designer_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(designer, field, value)

    session.add(designer)
    await session.commit()
    await session.refresh(designer)

    return designer


async def delete_designer(session: AsyncSession, id: int) -> bool:
    designer = await session.get(Designer, id)

    if designer is None:
        return False

    await session.delete(designer)
    await session.commit()

    return True
