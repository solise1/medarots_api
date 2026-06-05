import json
import os

from sqlmodel.ext.asyncio.session import AsyncSession

from app.db.session import engine
from app.models.designer import Designer
from app.models.medarot import Medarot
from app.models.medarot2core.medapart import MedapartArm, MedapartHead, MedapartLegs


async def main():
    async with AsyncSession(engine) as session:
        designers = await setup_designers(session)
        await setup_medarots(session, designers)
        await setup_core2_medaparts(session)


async def setup_designers(session: AsyncSession) -> dict[str, int]:
    path = "app/data/designers"

    designers: dict[str, int] = {}

    for filename in os.listdir(path):
        with open(f"{path}/{filename}") as f:
            data = json.load(f)
            designer = Designer(**data)

            session.add(designer)
            await session.commit()
            await session.refresh(designer)

            designers[designer.name] = designer.id  # ty:ignore[invalid-assignment]

    return designers


async def setup_medarots(session: AsyncSession, designers: dict[str, int]):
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


async def setup_core2_medaparts(session: AsyncSession):
    path = "app/data/core2/medaparts"
    for filename in os.listdir(path):
        with open(f"{path}/{filename}") as f:
            data = json.load(f)
            head = MedapartHead(**parse_part_data(data, "head"))  # ty:ignore[invalid-argument-type]
            right_arm = MedapartArm(**parse_part_data(data, "right_arm"))  # ty:ignore[invalid-argument-type]
            left_arm = MedapartArm(**parse_part_data(data, "left_arm"))  # ty:ignore[invalid-argument-type]
            legs = MedapartLegs(**parse_part_data(data, "legs"))  # ty:ignore[invalid-argument-type]

            session.add(head)
            session.add(right_arm)
            session.add(left_arm)
            session.add(legs)
            await session.commit()


def parse_part_data(data: dict[str, str], key: str) -> dict[str, str | int | bool]:
    output: dict[str, str | int | bool] = data[key]  # type: ignore

    if "power" in output:
        power: str = output["power"]  # type: ignore
        pierce: bool = not power[-1].isdigit()
        output["pierce"] = pierce
        if power[-1] == "@":
            power = power[:-1]
        elif "(chain)" in power:
            power = power.split(" ")[0]
        output["power"] = int(power)

    if "arm" in key:
        output["left"] = "left" in key

    for key, value in output.items():
        if isinstance(value, str) and value.isdigit():
            output[key] = int(value)

    return output
