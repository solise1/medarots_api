import os, json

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
                session.refresh(medarot)
