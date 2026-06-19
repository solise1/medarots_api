from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.m2core.skill import M2CoreSkill
from app.schemas.m2core.skill import (
    M2CoreSkillCreate,
    M2CoreSkillUpdate,
)
from app.services.m2core.internal_dependencies import get_base_skill


async def get_skills(
    session: AsyncSession, offset: int, limit: int
) -> tuple[int, Sequence[M2CoreSkill]]:
    total = (await session.scalar(select(func.count()).select_from(M2CoreSkill))) or 0

    statement = select(M2CoreSkill).offset(offset).limit(limit)
    skills = (await session.scalars(statement)).all()

    return (total, skills)


async def get_skill(session: AsyncSession, id: int) -> M2CoreSkill | None:
    return await session.get(M2CoreSkill, id)


async def get_skill_with_detail(session: AsyncSession, id: int) -> M2CoreSkill | None:
    statement = (
        select(M2CoreSkill)
        .options(selectinload(M2CoreSkill.skill))
        .where(M2CoreSkill.id == id)
    )

    return await session.scalar(statement)


async def create_skill(
    session: AsyncSession, skill_create: M2CoreSkillCreate
) -> M2CoreSkill:
    base_skill = await get_base_skill(session, skill_create)

    skill_create.skill_id = base_skill.id
    skill_create.name = None

    skill = M2CoreSkill(**skill_create.model_dump(exclude_none=True))

    session.add(skill)
    await session.commit()
    await session.refresh(skill)

    return skill


async def update_skill(
    session: AsyncSession, id: int, skill_update: M2CoreSkillUpdate
) -> M2CoreSkill | None:
    skill = await session.get(M2CoreSkill, id)

    if skill is None:
        return

    update_data = skill_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(skill, field, value)

    session.add(skill)
    await session.commit()
    await session.refresh(skill)

    return skill


async def delete_skill(session: AsyncSession, id: int) -> bool:
    skill = await session.get(M2CoreSkill, id)

    if skill is None:
        return False

    await session.delete(skill)
    await session.commit()

    return True
