from typing import Sequence

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.skill import Skill
from app.schemas.skill import SkillCreate, SkillUpdate


async def get_skills(
    session: AsyncSession, offset: int, limit: int
) -> tuple[int, Sequence[Skill]]:
    total = (await session.scalar(select(func.count()).select_from(Skill))) or 0

    statement = select(Skill).offset(offset).limit(limit)
    skills = (await session.scalars(statement)).all()

    return (total, skills)


async def get_skill(session: AsyncSession, id: int) -> Skill | None:
    return await session.get(Skill, id)


async def create_skill(session: AsyncSession, skill_create: SkillCreate) -> Skill:
    skill = Skill(**skill_create.model_dump())

    session.add(skill)
    await session.commit()
    await session.refresh(skill)

    return skill


async def update_skill(
    session: AsyncSession, id: int, skill_update: SkillUpdate
) -> Skill | None:
    skill = await session.get(Skill, id)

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
    skill = await session.get(Skill, id)

    if skill is None:
        return False

    await session.delete(skill)
    await session.commit()

    return True
