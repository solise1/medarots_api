import asyncio
import json
import os
from typing import TYPE_CHECKING

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import engine
from app.models.action import Action
from app.models.attribute import Attribute
from app.models.designer import Designer
from app.models.leg_type import LegType
from app.models.m2core.action import M2CoreAction
from app.models.m2core.attribute import M2CoreAttribute
from app.models.m2core.leg_type import M2CoreLegType
from app.models.m2core.medal import M2CoreMedal
from app.models.m2core.medapart_arm import M2CoreArm
from app.models.m2core.medapart_head import M2CoreHead
from app.models.m2core.medapart_legs import M2CoreLegs
from app.models.m2core.medarot import M2CoreMedarot
from app.models.m2core.skill import M2CoreSkill
from app.models.medal import Medal
from app.models.medapart import Medapart
from app.models.medarot import Medarot
from app.models.skill import Skill

if TYPE_CHECKING:
    ModelWithoutDependencies = (
        Action | Attribute | Designer | LegType | Medal | Medapart | Skill
    )

    M2CoreModels = (
        M2CoreAction
        | M2CoreAttribute
        | M2CoreLegType
        | M2CoreMedal
        | M2CoreArm
        | M2CoreHead
        | M2CoreLegs
        | M2CoreMedarot
        | M2CoreSkill
    )

    ModelWithDependencies = Medarot | Medapart | M2CoreModels


async def main():
    async with AsyncSession(engine) as session:
        base_dependencies = await setup_base(session)

        await setup_m2core(session, base_dependencies)


async def setup_base(
    session: AsyncSession, base_path="app/data"
) -> dict[str, dict[str, int]]:
    actions = await setup_without_dependencies(session, f"{base_path}/actions", Action)

    attributes = await setup_without_dependencies(
        session, f"{base_path}/attributes", Attribute
    )

    designers = await setup_without_dependencies(
        session, f"{base_path}/designers", Designer
    )

    leg_types = await setup_without_dependencies(
        session, f"{base_path}/leg_types", LegType
    )

    medals = await setup_without_dependencies(session, f"{base_path}/medals", Medal)

    skills = await setup_without_dependencies(session, f"{base_path}/skills", Skill)

    medarots = await setup_with_dependencies_from_str(
        session, f"{base_path}/medarots", Medarot, [("designer_id", designers)]
    )

    medaparts = await setup_with_dependencies_from_str(
        session, f"{base_path}/medaparts", Medapart, [("medarot_id", medarots)]
    )

    return {
        "actions": actions,
        "attributes": attributes,
        "designers": designers,
        "leg_types": leg_types,
        "medals": medals,
        "medarots": medarots,
        "skills": skills,
        "medaparts": medaparts,
    }


async def setup_m2core(
    session: AsyncSession,
    base_dependencies: dict[str, dict[str, int]],
    base_path="app/data/m2core",
) -> dict[str, dict[str, int]]:
    m2core_action_deps = [("action_id", base_dependencies["actions"])]
    m2core_actions = await setup_with_dependencies_from_str(
        session, f"{base_path}/actions", M2CoreAction, m2core_action_deps
    )

    m2core_attribute_deps = [("attribute_id", base_dependencies["attributes"])]
    m2core_attributes = await setup_with_dependencies_from_str(
        session, f"{base_path}/attributes", M2CoreAttribute, m2core_attribute_deps
    )

    m2core_leg_type_deps = [("leg_type_id", base_dependencies["leg_types"])]
    m2core_leg_types = await setup_with_dependencies_from_str(
        session, f"{base_path}/leg_types", M2CoreLegType, m2core_leg_type_deps
    )

    m2core_skill_deps = [("skill_id", base_dependencies["skills"])]
    m2core_skills = await setup_with_dependencies_from_str(
        session, f"{base_path}/skills", M2CoreSkill, m2core_skill_deps
    )

    m2core_medal_deps = [
        ("medal_id", base_dependencies["medals"]),
        ("m2core_attribute_id", m2core_attributes),
        ("m2core_skill_id", m2core_skills),
    ]
    m2core_medals = await setup_with_dependencies_from_str(
        session, f"{base_path}/medals", M2CoreMedal, m2core_medal_deps
    )

    m2core_medarot_deps = [("medarot_id", base_dependencies["medarots"])]
    m2core_medarots = await setup_with_dependencies_from_str(
        session, f"{base_path}/medarots", M2CoreMedarot, m2core_medarot_deps
    )

    m2core_medapart_deps = [
        ("medapart_id", base_dependencies["medaparts"]),
        ("m2core_medarot_id", m2core_medarots),
        ("m2core_skill_id", m2core_skills),
        ("m2core_action_id", m2core_actions),
        ("m2core_attribute_id", m2core_attributes),
        ("m2core_leg_type_id", m2core_leg_types),
    ]
    m2core_medaparts = await setup_m2core_medaparts(
        session, f"{base_path}/medaparts", m2core_medapart_deps
    )

    return {
        "m2core_actions": m2core_actions,
        "m2core_attributes": m2core_attributes,
        "m2core_leg_types": m2core_leg_types,
        "m2core_medals": m2core_medals,
        "m2core_medarots": m2core_medarots,
        "m2core_skills": m2core_skills,
        "m2core_arms": m2core_medaparts["arms"],
        "m2core_heads": m2core_medaparts["heads"],
        "m2core_legs": m2core_medaparts["legs"],
    }


async def setup_with_dependencies_from_str(
    session: AsyncSession,
    path: str,
    cls: type[ModelWithDependencies],
    dependencies: list[tuple[str, dict[str, int]]],
    return_dict: bool = True,
) -> dict[str, int]:
    rows = {}

    for filename in os.listdir(path):
        with open(f"{path}/{filename}") as f:
            data = json.load(f)

            for dependency in dependencies:
                dependency_id, dependency_rows = dependency
                dependency_attr = dependency_id.removesuffix("_id")

                if dependency_attr in data:
                    attr: str | None = data.pop(dependency_attr)
                    if attr is not None:
                        name: str = attr.lower()
                        data[dependency_id] = dependency_rows[name]
                    else:
                        data[dependency_id] = None

            row = cls(**data)
            session.add(row)
            await session.commit()
            await session.refresh(row)

            if return_dict:
                if isinstance(row, Medarot) or isinstance(row, Medapart):
                    rows[row.name.lower()] = row.id
                elif hasattr(row, "ingame_name"):
                    rows[row.ingame_name.lower()] = row.id

    return rows


async def setup_without_dependencies(
    session: AsyncSession,
    path: str,
    cls: type[ModelWithoutDependencies],
    return_dict: bool = True,
) -> dict[str, int]:
    rows = {}

    for filename in os.listdir(path):
        with open(f"{path}/{filename}") as f:
            data = json.load(f)
            row = cls(**data)

            session.add(row)
            await session.commit()
            await session.refresh(row)

            if return_dict:
                if hasattr(row, "name"):
                    rows[row.name.lower()] = row.id
                elif hasattr(row, "ingame_name"):
                    rows[row.ingame_name.lower()] = row.id

    return rows


async def setup_m2core_medaparts(
    session: AsyncSession, path: str, dependencies: list[tuple[str, dict[str, int]]]
) -> dict[str, dict[str, int]]:
    M2CORE_PART_TYPE_TO_CLS = {"arm": M2CoreArm, "head": M2CoreHead, "legs": M2CoreLegs}

    arms: dict[str, int] = {}
    heads: dict[str, int] = {}
    legs: dict[str, int] = {}

    for filename in os.listdir(path):
        with open(f"{path}/{filename}") as f:
            if not filename.endswith(".json"):
                continue

            medapart_type = filename.removesuffix(".json").split("_")[-1]
            cls = M2CORE_PART_TYPE_TO_CLS[medapart_type]

            data = json.load(f)

            for dependency in dependencies:
                dependency_id, dependency_rows = dependency
                dependency_attr = dependency_id.removesuffix("_id")

                if dependency_attr in data:
                    attr: str | None = data.pop(dependency_attr)
                    if attr is not None:
                        name: str = attr.lower()
                        data[dependency_id] = dependency_rows[name]
                    else:
                        data[dependency_id] = None

            row = cls(**data)
            session.add(row)
            await session.commit()
            await session.refresh(row)

            key = row.ingame_name.lower()

            match medapart_type:
                case "arm":
                    arms[key] = row.id
                case "head":
                    heads[key] = row.id
                case "legs":
                    legs[key] = row.id

    return {"arms": arms, "heads": heads, "legs": legs}


if __name__ == "__main__":
    asyncio.run(main())
