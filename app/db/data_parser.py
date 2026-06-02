import os, json

from app.models.medapart import MedapartArm, MedapartHead, MedapartLegs
from app.models.medarot import Medarot
from app.db.session import get_session

def load_medarots():
    path = "app/data/medarots"
    for session in get_session():
        for filename in os.listdir(path):
            with open(f'{path}/{filename}') as f:
                data = json.load(f)
                data["id"] = int(data["id"])
                medarot = Medarot(**data)

                if medarot.designer == "Horuma Rin":
                    medarot.designer = "Rin Horuma"

                session.add(medarot)
                session.commit()


def load_medaparts():
    path = "app/data/medaparts"
    for session in get_session():
        for filename in os.listdir(path):
            with open(f'{path}/{filename}') as f:
                data = json.load(f)
                head = MedapartHead(**parse_part_data(data, "head")) # pyright: ignore[reportArgumentType]
                right_arm = MedapartArm(**parse_part_data(data, "right_arm")) # pyright: ignore[reportArgumentType]
                left_arm = MedapartArm(**parse_part_data(data, "left_arm")) # pyright: ignore[reportArgumentType]
                legs = MedapartLegs(**parse_part_data(data, "legs")) # pyright: ignore[reportArgumentType]

                session.add(head)
                session.add(right_arm)
                session.add(left_arm)
                session.add(legs)
                session.commit()


def parse_part_data(data: dict[str, str | dict[str, str]], key: str) -> dict[str, str | int | bool]:
    output: dict[str, str | int | bool] = flatten_dict_data(data[key]) # type: ignore

    if "power" in output:
        power: str = output["power"] # type: ignore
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

# data can include a single dictionary called stats, this flattens it
def flatten_dict_data(data: dict[str, str | dict[str, str]]) -> dict[str, str]:
    if "stats" in data:
        stats: dict[str, str] = data.pop("stats") # type: ignore
        data = data | stats
    return data # type: ignore
