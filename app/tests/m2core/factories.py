from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.m2core.action import M2CoreAction
from app.models.m2core.attribute import M2CoreAttribute
from app.models.m2core.leg_type import M2CoreLegType
from app.models.m2core.medal import M2CoreMedal
from app.models.m2core.medapart_arm import M2CoreArm
from app.models.m2core.medapart_head import M2CoreHead
from app.models.m2core.medapart_legs import M2CoreLegs
from app.models.m2core.medarot import M2CoreMedarot
from app.models.m2core.skill import M2CoreSkill
from app.models.medapart import Medapart
from app.tests.factories import (
    cleanup_action,
    cleanup_attribute,
    cleanup_leg_type,
    cleanup_medal,
    cleanup_medapart,
    cleanup_medarot,
    cleanup_skill,
    create_action_and_return_id,
    create_attribute_and_return_id,
    create_leg_type_and_return_id,
    create_medal_and_return_id,
    create_medapart_and_return_id,
    create_medarot_and_return_id,
    create_skill_and_return_id,
)


async def create_m2core_action_and_return_id(session: AsyncSession) -> int:
    m2core_data = {
        "ingame_name": "Sword",
        "active_effect": None,
        "passive_effect": None,
    }

    action_id = await create_action_and_return_id(session)
    m2core_data["action_id"] = action_id
    m2core_action = M2CoreAction(**m2core_data)

    session.add(m2core_action)
    await session.commit()
    await session.refresh(m2core_action)

    return m2core_action.id


async def cleanup_m2core_action(session: AsyncSession) -> None:
    m2core_action = await session.scalar(
        select(M2CoreAction).where(M2CoreAction.ingame_name == "Sword")
    )
    if m2core_action:
        await session.delete(m2core_action)
        await session.commit()

    await cleanup_action(session)


async def create_m2core_attribute_and_return_id(session: AsyncSession) -> int:
    m2core_data = {"ingame_name": "Grapple"}

    attribute_id = await create_attribute_and_return_id(session)
    m2core_data["attribute_id"] = attribute_id
    m2core_attribute = M2CoreAttribute(**m2core_data)

    session.add(m2core_attribute)
    await session.commit()
    await session.refresh(m2core_attribute)

    return m2core_attribute.id


async def cleanup_m2core_attribute(session: AsyncSession) -> None:
    m2core_attribute = await session.scalar(
        select(M2CoreAttribute).where(M2CoreAttribute.ingame_name == "Grapple")
    )
    if m2core_attribute:
        await session.delete(m2core_attribute)
        await session.commit()

    await cleanup_attribute(session)


async def create_m2core_leg_type_and_return_id(session: AsyncSession) -> int:
    m2core_data = {
        "ingame_name": "Air",
        "description": 'Best when battling in "Plains" & "Desert" fields.',
    }

    leg_type_id = await create_leg_type_and_return_id(session)
    m2core_data["leg_type_id"] = leg_type_id
    m2core_leg_type = M2CoreLegType(**m2core_data)

    session.add(m2core_leg_type)
    await session.commit()
    await session.refresh(m2core_leg_type)

    return m2core_leg_type.id


async def cleanup_m2core_leg_type(session: AsyncSession) -> None:
    m2core_leg_type = await session.scalar(
        select(M2CoreLegType).where(M2CoreLegType.ingame_name == "Air")
    )
    if m2core_leg_type:
        await session.delete(m2core_leg_type)
        await session.commit()

    await cleanup_leg_type(session)


async def create_m2core_medal_and_return_id(session: AsyncSession) -> int:
    medal_id = await create_medal_and_return_id(session)
    m2core_attribute_id = await create_m2core_attribute_and_return_id(session)
    m2core_skill_id = await create_m2core_skill_and_return_id(session)

    m2core_data = {
        "ingame_name": "Squid",
        "compatibility_bonus": 7,
        "letter": "I",
        "medal_id": medal_id,
        "m2core_attribute_id": m2core_attribute_id,
        "m2core_skill_id": m2core_skill_id,
    }

    m2core_medal = M2CoreMedal(**m2core_data)

    session.add(m2core_medal)
    await session.commit()
    await session.refresh(m2core_medal)

    return m2core_medal.id


async def cleanup_m2core_medal(session: AsyncSession) -> None:
    m2core_medal = await session.scalar(
        select(M2CoreMedal).where(M2CoreMedal.ingame_name == "Squid")
    )
    if m2core_medal:
        await session.delete(m2core_medal)
        await session.commit()

    await cleanup_medal(session)
    await cleanup_m2core_attribute(session)
    await cleanup_m2core_skill(session)


async def create_m2core_arm_and_return_id(session: AsyncSession) -> int:
    deps = await _setup_m2core_medapart_dependencies(session)

    m2core_data = {
        "ingame_name": "Electo Missile",
        "part_number": "BAT-12",
        "armor": 30,
        "power": 3,
        "pierce": True,
        "success": 28,
        "charge": 14,
        "radiation": 8,
        "left": False,
        "medapart_id": deps["medapart_id"],
        "m2core_attribute_id": deps["m2core_attribute_id"],
        "m2core_medarot_id": deps["m2core_medarot_id"],
        "m2core_skill_id": deps["m2core_skill_id"],
        "m2core_action_id": deps["m2core_action_id"],
    }

    m2core_arm = M2CoreArm(**m2core_data)

    session.add(m2core_arm)
    await session.commit()
    await session.refresh(m2core_arm)

    return m2core_arm.id


async def cleanup_m2core_arm(session: AsyncSession) -> None:
    m2core_arm = await session.scalar(
        select(M2CoreArm).where(M2CoreArm.ingame_name == "Electo Missile")
    )
    if m2core_arm:
        await session.delete(m2core_arm)
        await session.commit()

    await _cleanup_m2core_medapart_dependencies(session)


async def create_m2core_head_and_return_id(session: AsyncSession) -> int:
    deps = await _setup_m2core_medapart_dependencies(session)

    m2core_data = {
        "ingame_name": "Psycho Missile",
        "part_number": "BAT-11",
        "armor": 35,
        "power": 8,
        "pierce": True,
        "success": 21,
        "uses": 8,
        "medapart_id": deps["medapart_id"],
        "m2core_attribute_id": deps["m2core_attribute_id"],
        "m2core_medarot_id": deps["m2core_medarot_id"],
        "m2core_skill_id": deps["m2core_skill_id"],
        "m2core_action_id": deps["m2core_action_id"],
    }

    m2core_head = M2CoreHead(**m2core_data)

    session.add(m2core_head)
    await session.commit()
    await session.refresh(m2core_head)

    return m2core_head.id


async def cleanup_m2core_head(session: AsyncSession) -> None:
    m2core_head = await session.scalar(
        select(M2CoreHead).where(M2CoreHead.ingame_name == "Psycho Missile")
    )
    if m2core_head:
        await session.delete(m2core_head)
        await session.commit()

    await _cleanup_m2core_medapart_dependencies(session)


async def create_m2core_legs_and_return_id(session: AsyncSession) -> int:
    deps = await _setup_m2core_medapart_dependencies(session, legs=True)

    m2core_data = {
        "ingame_name": "Grave",
        "part_number": "BAT-14",
        "armor": 25,
        "propulsion": 67,
        "evasion": 48,
        "defense": 37,
        "proximity": 14,
        "remoteness": 23,
        "medapart_id": deps["medapart_id"],
        "m2core_attribute_id": deps["m2core_attribute_id"],
        "m2core_medarot_id": deps["m2core_medarot_id"],
        "m2core_leg_type_id": deps["m2core_leg_type_id"],
    }

    m2core_legs = M2CoreLegs(**m2core_data)

    session.add(m2core_legs)
    await session.commit()
    await session.refresh(m2core_legs)

    return m2core_legs.id


async def cleanup_m2core_legs(session: AsyncSession) -> None:
    m2core_legs = await session.scalar(
        select(M2CoreLegs).where(M2CoreLegs.ingame_name == "Grave")
    )
    if m2core_legs:
        await session.delete(m2core_legs)
        await session.commit()

    await _cleanup_m2core_medapart_dependencies(session, legs=True)


async def create_m2core_medarot_and_return_id(
    session: AsyncSession, medarot_id: int | None = None
) -> int:
    m2core_data = {"ingame_name": "Noctobat", "model_number": "BAT-1"}

    if medarot_id is None:
        medarot_id = await create_medarot_and_return_id(session)
    m2core_data["medarot_id"] = medarot_id
    m2core_medarot = M2CoreMedarot(**m2core_data)

    session.add(m2core_medarot)
    await session.commit()
    await session.refresh(m2core_medarot)

    return m2core_medarot.id


async def cleanup_m2core_medarot(session: AsyncSession) -> None:
    m2core_medarot = await session.scalar(
        select(M2CoreMedarot).where(M2CoreMedarot.ingame_name == "Noctobat")
    )
    if m2core_medarot:
        await session.delete(m2core_medarot)
        await session.commit()

    await cleanup_medarot(session)


async def create_m2core_skill_and_return_id(session: AsyncSession) -> int:
    m2core_data = {
        "ingame_name": "Strike",
        "description": "User can dodge but can't defend during cooldown.",
        "proximity": True,
        "attack": True,
    }

    skill_id = await create_skill_and_return_id(session)
    m2core_data["skill_id"] = skill_id
    m2core_skill = M2CoreSkill(**m2core_data)

    session.add(m2core_skill)
    await session.commit()
    await session.refresh(m2core_skill)

    return m2core_skill.id


async def cleanup_m2core_skill(session: AsyncSession) -> None:
    m2core_skill = await session.scalar(
        select(M2CoreSkill).where(M2CoreSkill.ingame_name == "Strike")
    )
    if m2core_skill:
        await session.delete(m2core_skill)
        await session.commit()

    await cleanup_skill(session)


async def _setup_m2core_medapart_dependencies(
    session: AsyncSession, legs=False
) -> dict[str, int]:
    medapart_id = await create_medapart_and_return_id(session)
    medarot_id = (await session.get(Medapart, medapart_id)).medarot_id  #  ty:ignore
    m2core_attribute_id = await create_m2core_attribute_and_return_id(session)
    m2core_medarot_id = await create_m2core_medarot_and_return_id(
        session, medarot_id=medarot_id
    )
    if legs:
        m2core_leg_type_id = await create_m2core_leg_type_and_return_id(session)
        return {
            "medapart_id": medapart_id,
            "m2core_medarot_id": m2core_medarot_id,
            "m2core_attribute_id": m2core_attribute_id,
            "m2core_leg_type_id": m2core_leg_type_id,
        }
    else:
        m2core_skill_id = await create_m2core_skill_and_return_id(session)
        m2core_action_id = await create_m2core_action_and_return_id(session)
        return {
            "medapart_id": medapart_id,
            "m2core_medarot_id": m2core_medarot_id,
            "m2core_attribute_id": m2core_attribute_id,
            "m2core_skill_id": m2core_skill_id,
            "m2core_action_id": m2core_action_id,
        }


async def _cleanup_m2core_medapart_dependencies(
    session: AsyncSession, legs=False
) -> None:
    if legs:
        await cleanup_m2core_leg_type(session)
    else:
        await cleanup_m2core_action(session)
        await cleanup_m2core_skill(session)
    await cleanup_m2core_attribute(session)
    await cleanup_medapart(session, deep_clean=False)
    await cleanup_m2core_medarot(session)
