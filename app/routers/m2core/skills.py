from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import validate_write_key
from app.db.session import get_session
from app.models.m2core.skill import M2CoreSkill
from app.schemas.attribution import (
    Attribution,
    MedapediaAttribution,
    ResponseWithAttribution,
)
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


@router.get("/skills")
async def read_skills(
    session: SessionDep,
    offset: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
) -> ResponseWithAttribution[M2CoreSkillPaginatedList]:
    total, skills = await skill_service.get_skills(session, offset, limit)
    has_more = offset + len(skills) < total

    attributions = []
    notes = None
    skill_list = []

    for skill in skills:
        skill_list.append(M2CoreSkillRead.model_validate(skill))
        attribution, note = get_attributions_with_notes(skill)
        if notes is None:
            notes = note
        if attribution not in attributions:
            attributions.append(attribution)

    paginated_list = M2CoreSkillPaginatedList(
        m2core_skills=skill_list,
        offset=offset,
        limit=limit,
        total=total,
        has_more=has_more,
    )

    return ResponseWithAttribution(
        data=paginated_list, attributions=[attribution], attribution_notes=notes
    )


@router.get("/skills/{id}")
async def read_skill(
    id: int, session: SessionDep, detail: bool = False
) -> ResponseWithAttribution[M2CoreSkillRead | M2CoreSkillDetail]:
    if detail:
        skill = await read_skill_detail(id, session)
    else:
        skill = await read_skill_lean(id, session)

    if skill is None:
        raise HTTPException(status_code=404, detail="M2CoreSkill not found")

    attribution, notes = get_attributions_with_notes(skill)

    return ResponseWithAttribution(
        data=skill, attributions=[attribution], attribution_notes=notes
    )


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


# Helpers
def get_attributions_with_notes(
    skill: M2CoreSkill | M2CoreSkillRead | M2CoreSkillDetail,
) -> tuple[Attribution, str | None]:
    if isinstance(skill, M2CoreSkillDetail):
        skill_name = skill.m2core_skill_data.ingame_name
        is_attack = skill.m2core_skill_data.attack
    else:
        skill_name = skill.ingame_name
        is_attack = skill.attack

    if is_attack:
        if skill_name == "Berserk":
            skill_name = "Reckless"
        elif skill_name == "Aim Shot":
            skill_name = "Snipe"
        page = f"{skill_name}_(skill)"
        notes = None
    else:
        page = "Actions_in_Medarot_2_Core"
        notes = f"Based on https://medarot.meowcorp.us/wiki/{page} and on the original game."

    attribution = MedapediaAttribution(
        source_url=f"https://medarot.meowcorp.us/wiki/{page}"
    )

    return (attribution, notes)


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
