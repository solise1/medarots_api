from typing import Sequence

from sqlmodel import Session, or_, select

from app.models.medarot import Medarot, MedarotCreate, MedarotUpdate

def get_medarots(session: Session, offset: int, limit: int) -> Sequence[Medarot]:
    return session.exec(select(Medarot).offset(offset).limit(limit)).all()


def get_medarot(name: str, session: Session) -> Medarot | None:
    return find_medabot_by_name(name.capitalize(), session)


def create_medarot(medarot_create: MedarotCreate, session: Session) -> Medarot:
    medarot = Medarot.model_validate(medarot_create)

    session.add(medarot)
    session.commit()
    session.refresh(medarot)

    return medarot


def update_medarot(name: str, medarot_update: MedarotUpdate, session: Session) -> Medarot | None:
    medarot = find_medabot_by_name(name.capitalize(), session)

    if medarot is None:
        return

    update_data = medarot_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(medarot, field, value)

    session.add(medarot)
    session.commit()
    session.refresh(medarot)

    return medarot


def delete_medarot(id: int, session: Session) -> bool:
    medarot = session.get(Medarot, id)

    if medarot:
        session.delete(medarot)
        session.commit()
        return True

    return False


def find_medabot_by_name(name: str, session: Session) -> Medarot | None:
    statement = select(Medarot).filter(or_(
        Medarot.name == name,
        Medarot.english == name,
        Medarot.japanese == name,
    ))
    return session.exec(statement).first()
