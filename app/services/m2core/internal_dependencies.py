from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.action import Action
from app.models.attribute import Attribute
from app.models.leg_type import LegType
from app.models.m2core.medarot import M2CoreMedarot
from app.models.medal import Medal
from app.models.medapart import Medapart
from app.models.medarot import Medarot
from app.models.skill import Skill
from app.schemas.m2core.action import M2CoreActionCreate
from app.schemas.m2core.attribute import M2CoreAttributeCreate
from app.schemas.m2core.leg_type import M2CoreLegTypeCreate
from app.schemas.m2core.medal import M2CoreMedalCreate
from app.schemas.m2core.medapart_arm import M2CoreArmCreate
from app.schemas.m2core.medapart_head import M2CoreHeadCreate
from app.schemas.m2core.medapart_legs import M2CoreLegsCreate
from app.schemas.m2core.medarot import M2CoreMedarotCreate
from app.schemas.m2core.skill import M2CoreSkillCreate


class DependencyNotFoundError(Exception):
    pass


MedapartCreate = M2CoreArmCreate | M2CoreHeadCreate | M2CoreLegsCreate


async def get_base_action(
    session: AsyncSession, action_create: M2CoreActionCreate
) -> Action:
    if action_create.action_id is not None:
        statement = select(Action).where(Action.id == action_create.action_id)
    else:
        statement = select(Action).where(Action.name == action_create.name)

    action = await session.scalar(statement)

    if action is None:
        raise DependencyNotFoundError("Action not found.")

    return action


async def get_base_attribute(
    session: AsyncSession, attribute_create: M2CoreAttributeCreate
) -> Attribute:
    if attribute_create.attribute_id is not None:
        statement = select(Attribute).where(
            Attribute.id == attribute_create.attribute_id
        )
    else:
        statement = select(Attribute).where(Attribute.name == attribute_create.name)

    attribute = await session.scalar(statement)

    if attribute is None:
        raise DependencyNotFoundError("Action not found.")

    return attribute


async def get_base_leg_type(
    session: AsyncSession, leg_type_create: M2CoreLegTypeCreate
) -> LegType:
    if leg_type_create.leg_type_id is not None:
        statement = select(LegType).where(LegType.id == leg_type_create.leg_type_id)
    else:
        statement = select(LegType).where(LegType.name == leg_type_create.name)

    leg_type = await session.scalar(statement)

    if leg_type is None:
        raise DependencyNotFoundError("LegType not found.")

    return leg_type


async def get_base_medal(
    session: AsyncSession, medal_create: M2CoreMedalCreate
) -> Medal:
    if medal_create.medal_id is not None:
        statement = select(Medal).where(Medal.id == medal_create.medal_id)
    else:
        statement = select(Medal).where(Medal.name == medal_create.name)

    medal = await session.scalar(statement)

    if medal is None:
        raise DependencyNotFoundError("Medal not found.")

    return medal


async def get_base_medapart(
    session: AsyncSession, medapart_create: MedapartCreate
) -> Medapart:
    if medapart_create.medapart_id is not None:
        statement = select(Medapart).where(Medapart.id == medapart_create.medapart_id)
    else:
        statement = select(Medapart).where(Medapart.name == medapart_create.name)

    medapart = await session.scalar(statement)

    if medapart is None:
        raise DependencyNotFoundError("Medapart not found.")

    return medapart


async def get_base_medarot(
    session: AsyncSession, medarot_create: M2CoreMedarotCreate
) -> Medarot:
    if medarot_create.medarot_id is not None:
        statement = select(Medarot).where(Medarot.id == medarot_create.medarot_id)
    else:
        statement = select(Medarot).where(Medarot.name == medarot_create.name)

    medarot = await session.scalar(statement)

    if medarot is None:
        raise DependencyNotFoundError("Medarot not found.")

    return medarot


async def get_m2core_medarot(
    session: AsyncSession, medapart_create: MedapartCreate
) -> M2CoreMedarot:
    medarot = await session.get(M2CoreMedarot, medapart_create.m2core_medarot_id)

    if medarot is None:
        raise DependencyNotFoundError("M2CoreMedarot not found.")

    return medarot


async def get_base_skill(
    session: AsyncSession, skill_create: M2CoreSkillCreate
) -> Skill:
    if skill_create.skill_id is not None:
        statement = select(Skill).where(Skill.id == skill_create.skill_id)
    else:
        statement = select(Skill).where(Skill.name == skill_create.name)

    skill = await session.scalar(statement)

    if skill is None:
        raise DependencyNotFoundError("Skill not found.")

    return skill
