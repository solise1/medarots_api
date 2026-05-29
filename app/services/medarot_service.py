from typing import Sequence

from sqlmodel import Session, or_, select

from app.models.medarot import Medarot, MedarotCreate, MedarotUpdate

def get_medarots(session: Session, offset: int, limit: int) -> Sequence[Medarot]:
    return session.exec(select(Medarot).offset(offset).limit(limit)).all()


def get_medarot(name: str, session: Session) -> Medarot | None:
    return find_medabot_by_name(name, session)


def create_medarot(medarot: MedarotCreate, session: Session) -> Medarot:
    db_medarot = Medarot.model_validate(medarot)

    session.add(db_medarot)
    session.commit()
    session.refresh(db_medarot)

    return db_medarot


def update_medarot(name: str, medarot: MedarotUpdate, session: Session) -> Medarot | None:
    db_medarot = get_medarot(name, session)
    if db_medarot is None:
        return

    data = medarot.model_dump(exclude_unset=True)
    db_medarot.sqlmodel_update(data)

    session.add(db_medarot)
    session.commit()
    session.refresh(db_medarot)

    return db_medarot


def find_medabot_by_name(name: str, session: Session) -> Medarot | None:
    statement = select(Medarot).filter(or_(
        Medarot.name == name.capitalize(),
        Medarot.english == name.capitalize(),
        Medarot.japanese == name,
    ))
    return session.exec(statement).first() # type: ignore
