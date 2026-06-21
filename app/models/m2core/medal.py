from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.m2core.attribute import M2CoreAttribute
    from app.models.m2core.skill import M2CoreSkill
    from app.models.medal import Medal


class M2CoreMedal(BaseModel):
    """
    Most Medals have an attribute and a compatibility_bonus when its attribute matches the
    Medaparts'. There are some exceptions, like the Cat Medal, which would have a
    compatibility_bonus of 0 and an attribute_id of None.

    Additionally they have a m2core_skill_id which represents the Target/Aim, which indicate
    what Medaparts the Medarot will target first. For example, Kabuto targets Strike parts.

    The field is simply called m2core_skill_id for convention, but for a frontend the skill
    there should probably be called Target or Aim.
    """

    __tablename__ = "m2core_medal"

    id: Mapped[int] = mapped_column(primary_key=True)

    ingame_name: Mapped[str] = mapped_column(String(30), index=True, unique=True)
    compatibility_bonus: Mapped[int]
    letter: Mapped[str | None] = mapped_column(
        String(1), index=True, unique=True, nullable=True
    )

    m2core_attribute_id: Mapped[int | None] = mapped_column(
        ForeignKey("m2core_attribute.id"), nullable=True
    )
    m2core_skill_id: Mapped[int] = mapped_column(ForeignKey("m2core_skill.id"))
    medal_id: Mapped[int] = mapped_column(ForeignKey("medal.id"), unique=True)

    m2core_attribute: Mapped[M2CoreAttribute] = relationship(
        back_populates="m2core_medal"
    )
    m2core_skill: Mapped[M2CoreSkill] = relationship(back_populates="m2core_medals")

    medal: Mapped[Medal] = relationship(back_populates="m2core_medal")

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "ingame_name": self.ingame_name,
            "compatibility_bonus": self.compatibility_bonus,
            "m2core_attribute_id": self.m2core_attribute_id,
            "m2core_skill_id": self.m2core_skill_id,
            "medal_id": self.medal_id,
        }
        return self._repr(**fields)
