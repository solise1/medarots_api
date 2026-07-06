from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.medapart import Medapart
from app.schemas.medapart import MedapartCreate, MedapartUpdate


async def get_medaparts(
    session: AsyncSession, offset: int, limit: int
) -> tuple[int, Sequence[Medapart]]:
    total = (await session.scalar(select(func.count()).select_from(Medapart))) or 0

    statement = (
        select(Medapart)
        .options(selectinload(Medapart.medarot))
        .offset(offset)
        .limit(limit)
    )

    medaparts = (await session.scalars(statement)).all()

    return (total, medaparts)


async def get_medapart(session: AsyncSession, id: int) -> Medapart | None:
    statement = (
        select(Medapart)
        .options(selectinload(Medapart.medarot))
        .where(Medapart.id == id)
    )
    return await session.scalar(statement)


async def create_medapart(
    session: AsyncSession, medapart_create: MedapartCreate
) -> Medapart:
    medapart = Medapart(**medapart_create.model_dump())

    session.add(medapart)
    await session.commit()
    await session.refresh(medapart)

    return medapart


async def update_medapart(
    session: AsyncSession, id: int, medapart_update: MedapartUpdate
) -> Medapart | None:
    medapart = await session.get(Medapart, id)

    if medapart is None:
        return

    update_data = medapart_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(medapart, field, value)

    session.add(medapart)
    await session.commit()
    await session.refresh(medapart)

    return medapart


async def delete_medapart(session: AsyncSession, id: int) -> bool:
    medapart = await session.get(Medapart, id)

    if medapart is None:
        return False

    await session.delete(medapart)
    await session.commit()

    return True
