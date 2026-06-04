from typing import Sequence

from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import or_, select

from app.models.medarot import Medarot, MedarotCreate, MedarotUpdate

async def get_medarots(session: AsyncSession, offset: int, limit: int) -> Sequence[Medarot]:
    statement = select(Medarot).offset(offset).limit(limit)
    result = await session.exec(statement)
    return result.all()


async def get_medarot(model_number: str, session: AsyncSession) -> Medarot | None:
    medarot = await session.get(Medarot, model_number)
    return medarot


async def create_medarot(medarot_create: MedarotCreate, session: AsyncSession) -> Medarot:
    medarot = Medarot.model_validate(medarot_create)

    session.add(medarot)
    await session.commit()
    await session.refresh(medarot)

    return medarot


async def update_medarot(model_number: str, medarot_update: MedarotUpdate, session: AsyncSession) -> Medarot | None:
    medarot = await session.get(Medarot, model_number)

    if medarot is None:
        return

    update_data = medarot_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(medarot, field, value)

    session.add(medarot)
    await session.commit()
    await session.refresh(medarot)

    return medarot


async def delete_medarot(model_number: str, session: AsyncSession) -> bool:
    medarot = await session.get(Medarot, model_number)

    if medarot:
        await session.delete(medarot)
        await session.commit()
        return True

    return False


# TODO: Replace for more flexible querying of any indexed files
async def find_medabot_by_name(name: str, session: AsyncSession) -> Medarot | None:
    statement = select(Medarot).filter(or_(
        Medarot.name == name,
        Medarot.english == name,
        Medarot.japanese == name,
    ))
    return (await session.exec(statement)).one()
