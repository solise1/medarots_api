from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.m2core.skill import M2CoreSkill
from app.schemas.m2core.skill import (
    M2CoreSkillCreate,
    M2CoreSkillData,
    M2CoreSkillDetail,
    M2CoreSkillPaginatedList,
    M2CoreSkillRead,
    M2CoreSkillUpdate,
)
from app.schemas.skill import SkillRead
from app.services.m2core import skill_service
from app.services.m2core.internal_dependencies import DependencyNotFoundError

router = APIRouter(prefix="/api/v1/m2core", tags=["m2core_skills"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


# Helpers
async def read_skill_detail(id: int, session: SessionDep) -> M2CoreSkillDetail | None:
    skill = await skill_service.get_skill_with_detail(session, id)

    if skill is None:
        return

    m2core = M2CoreSkillData.model_validate(skill)
    general = SkillRead.model_validate(skill.skill)

    return M2CoreSkillDetail(m2core_skill_data=m2core, general_skill_data=general)


async def read_skill_lean(id: int, session: SessionDep) -> M2CoreSkillRead | None:
    skill = await skill_service.get_skill(session, id)

    if skill is None:
        return

    return M2CoreSkillRead.model_validate(skill)


# Endpoints
@router.get("/skills", response_model=M2CoreSkillPaginatedList)
async def read_skills(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> M2CoreSkillPaginatedList:
    total, skills = await skill_service.get_skills(session, offset, limit)
    has_more = offset + len(skills) < total

    return M2CoreSkillPaginatedList(
        m2core_skills=[M2CoreSkillRead.model_validate(skill) for skill in skills],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )


@router.get("/skills/{id}")
async def read_skill(
    id: int, session: SessionDep, detail: bool = False
) -> M2CoreSkillRead | M2CoreSkillDetail:
    if detail:
        skill = await read_skill_detail(id, session)
    else:
        skill = await read_skill_lean(id, session)

    if skill is None:
        raise HTTPException(status_code=404, detail="M2CoreSkill not found")

    return skill


@router.post("/skills", response_model=M2CoreSkillRead, status_code=201)
async def create_skill(
    skill_create: M2CoreSkillCreate, session: SessionDep, _: ValidateWriteKey
) -> M2CoreSkill:
    try:
        return await skill_service.create_skill(session, skill_create)
    except DependencyNotFoundError:
        raise HTTPException(
            status_code=404, detail="Skill not found with the id or name provided"
        )


@router.patch("/skills/{id}", response_model=M2CoreSkillRead)
async def update_skill(
    id: int,
    skill_update: M2CoreSkillUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> M2CoreSkill:
    skill = await skill_service.update_skill(session, id, skill_update)

    if skill is None:
        raise HTTPException(status_code=404, detail="M2CoreSkill not found")

    return skill


@router.delete("/skills/{id}", status_code=204)
async def delete_skill(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await skill_service.delete_skill(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="M2CoreSkill not found")
