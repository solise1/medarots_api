from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.action import Action
from app.models.attribute import Attribute
from app.models.designer import Designer
from app.models.leg_type import LegType
from app.models.medal import Medal
from app.models.medarot import Medarot
from app.models.skill import Skill


async def create_action_and_return_id(session: AsyncSession) -> int:
    action = Action(**{"name": "Sword", "japanese": "ソード"})

    session.add(action)
    await session.commit()
    await session.refresh(action)

    return action.id


async def create_attribute_and_return_id(session: AsyncSession) -> int:
    action = Attribute(**{"name": "Fight", "japanese": "かくとう"})

    session.add(action)
    await session.commit()
    await session.refresh(action)

    return action.id


async def create_designer_and_return_id(session: AsyncSession) -> int:
    designer = Designer(
        **{
            "name": "Rin Horuma",
            "japanese": "ほるまりん",
            "bio": 'Rin Horuma is a manga artist and designer that is the original creator of the Medarot franchise and the author of the main manga series that ran in Comic BomBom from 1997-2003.\nIn addition to creating the overall concept and setting, he designed most of the characters and Medarots that appear in the series (specifically for Medarot 1-3, DS, 7, Dual, 8, and a handful from the other games).\nFrom 2007-2008, Rin Horuma wrote a short doujinshi series called Meda 2043 under the pseudonym "Horu0rin" (ほる○りん) as an unofficial continuation of the manga.\nWhen Medarot DS was announced in 2009, he became the official president of the in-universe "Medarot Company" and started a blog on the official Medarot website. The blog features posts about Medarot-related news and information on the design process, in addition to posts about his personal projects and everyday life.\nIn 2017 he start doing short humorous strips titled Medarot Tepid that ran in Weekly Medarot Communication.',
        }
    )

    session.add(designer)
    await session.commit()
    await session.refresh(designer)

    return designer.id


async def create_leg_type_and_return_id(session: AsyncSession) -> int:
    leg_type = LegType(**{"name": "Flying", "japanese": "飛行"})

    session.add(leg_type)
    await session.commit()
    await session.refresh(leg_type)

    return leg_type.id


async def create_medal_and_return_id(session: AsyncSession) -> int:
    medal = Medal(**{"name": "Kraken", "japanese": "クラーケン"})

    session.add(medal)
    await session.commit()
    await session.refresh(medal)

    return medal.id


async def find_or_create_medarot_and_return_id(session: AsyncSession) -> int:
    gaufbullet = {
        "name": "Gaufbullet",
        "japanese": "ゴーフバレット",
        "male": True,
        "motif": "Bat",
        "description": None,
    }

    medarot = await session.scalar(
        select(Medarot).where(Medarot.name == gaufbullet["name"])
    )

    if medarot is not None:
        return medarot.id

    designer_id = await create_designer_and_return_id(session)
    gaufbullet["designer_id"] = designer_id
    medarot = Medarot(**gaufbullet)

    session.add(medarot)
    await session.commit()
    await session.refresh(medarot)

    return medarot.id


async def create_skill_and_return_id(session: AsyncSession) -> int:
    skill = Skill(**{"name": "Strike", "japanese": "なぐる"})

    session.add(skill)
    await session.commit()
    await session.refresh(skill)

    return skill.id
