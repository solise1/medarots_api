from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.skill import Skill
from app.schemas.skill import SkillCreate, SkillPaginatedList, SkillRead, SkillUpdate
from app.services import skill_service

router = APIRouter(prefix="/api/v1", tags=["skills"])
SessionDep = Annotated[AsyncSession, Depends(get_session)]
ValidateWriteKey = Annotated[bool, Depends(validate_write_key)]


@router.get("/skills", response_model=SkillPaginatedList)
async def read_skills(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> SkillPaginatedList:
    total, skills = await skill_service.get_skills(session, offset, limit)
    has_more = offset + len(skills) < total

    return SkillPaginatedList(
        skills=[SkillRead.model_validate(skill) for skill in skills],
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )


@router.get("/skills/{id}", response_model=SkillRead)
async def read_skill(id: int, session: SessionDep) -> Skill:
    skill = await skill_service.get_skill(session, id)

    if skill is None:
        raise HTTPException(status_code=404, detail="Skill not found")

    return skill


@router.post("/skills", response_model=SkillRead, status_code=201)
async def create_skill(
    skill_create: SkillCreate, session: SessionDep, _: ValidateWriteKey
) -> Skill:
    return await skill_service.create_skill(session, skill_create)


@router.patch("/skills/{id}", response_model=SkillRead)
async def update_skill(
    id: int,
    skill_update: SkillUpdate,
    session: SessionDep,
    _: ValidateWriteKey,
) -> Skill:
    skill = await skill_service.update_skill(session, id, skill_update)

    if skill is None:
        raise HTTPException(status_code=404, detail="Skill not found")

    return skill


@router.delete("/skills/{id}", status_code=204)
async def delete_skill(id: int, session: SessionDep, _: ValidateWriteKey) -> None:
    success = await skill_service.delete_skill(session, id)

    if not success:
        raise HTTPException(status_code=404, detail="Skill not found")
