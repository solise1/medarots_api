import json
import os

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import engine
from app.models.action import Action
from app.models.attribute import Attribute
from app.models.base_model import BaseModel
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

AnyModel = (
    Action
    | Attribute
    | Designer
    | LegType
    | Medal
    | Medarot
    | Medapart
    | Skill
    | M2CoreAction
    | M2CoreAttribute
    | M2CoreLegType
    | M2CoreMedal
    | M2CoreMedarot
    | M2CoreArm
    | M2CoreHead
    | M2CoreLegs
    | M2CoreSkill
)


async def main():
    async with AsyncSession(engine) as session:
        await setup_base(session)

        await setup_m2core(session)


async def setup_base(session: AsyncSession) -> dict[str, dict[str, int]]:
    actions = await setup_without_dependencies(session, "app/data/actions", Action)

    attributes = await setup_without_dependencies(
        session, "app/data/attributes", Attribute
    )

    designers = await setup_without_dependencies(
        session, "app/data/designers", Designer
    )

    leg_types = await setup_without_dependencies(session, "app/data/leg_types", LegType)

    medals = await setup_without_dependencies(session, "app/data/medals", Medal)

    medarots = await setup_with_dependencies(
        session, "app/data/medarots", Medarot, [(Designer, designers)]
    )

    skills = await setup_without_dependencies(session, "app/data/skills", Skill)

    # TODO: serialize medaparts and implement
    # medaparts = await setup_without_dependencies(session, "app/data/medaparts", Medapart)

    return {
        "actions": actions,
        "attributes": attributes,
        "designers": designers,
        "leg_types": leg_types,
        "medals": medals,
        "medarots": medarots,
        "skills": skills,
        # "medaparts": medaparts,
    }


async def setup_m2core(session: AsyncSession) -> None:
    return


async def setup_with_dependencies(
    session: AsyncSession,
    path: str,
    cls,
    dependencies: list[tuple[AnyModel, dict[str, int]]],
):
    path = "app/data/medarots"

    for filename in os.listdir(path):
        with open(f"{path}/{filename}") as f:
            data = json.load(f)
            data["id"] = int(data["id"])

            medarot2core_number = int(filename.split(".")[0])  # "1.json" => 1
            data["medarot2core_number"] = medarot2core_number

            designer = data.pop("designer")

            if designer == "Horuma Rin":
                designer = "Rin Horuma"

            if designer in designers:
                data["designer_id"] = designers[designer]

            medarot = Medarot(**data)

            session.add(medarot)
            await session.commit()


async def setup_without_dependencies(
    session: AsyncSession, path: str, cls: type[AnyModel], return_dict: bool = False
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
                if hasattr(cls, "name"):
                    rows[row.name] = row.id  # ty: ignore
                elif hasattr(cls, "ingame_name"):
                    rows[row.ingame_name] = row.id  # ty: ignore

    return rows


# async def setup_core2_medaparts(session: AsyncSession):
#     path = "app/data/core2/medaparts"
#     for filename in os.listdir(path):
#         with open(f"{path}/{filename}") as f:
#             data = json.load(f)
#             head = MedapartHead(**parse_part_data(data, "head"))
#             right_arm = MedapartArm(**parse_part_data(data, "right_arm"))
#             left_arm = MedapartArm(**parse_part_data(data, "left_arm"))
#             legs = MedapartLegs(**parse_part_data(data, "legs"))

#             session.add(head)
#             session.add(right_arm)
#             session.add(left_arm)
#             session.add(legs)
#             await session.commit()
