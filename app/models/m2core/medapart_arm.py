from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.attribute import Attribute
    from app.models.m2core.action import M2CoreAction
    from app.models.m2core.medarot import M2CoreMedarot
    from app.models.m2core.skill import M2CoreSkill
    from app.models.medapart import Medapart


class M2CoreArm(BaseModel):
    __tablename__ = "m2core_arm"

    id: Mapped[int] = mapped_column(primary_key=True)

    ingame_name: Mapped[str] = mapped_column(String(30), index=True)
    part_number: Mapped[str] = mapped_column(String(6), nullable=False, unique=True)
    armor: Mapped[int]

    power: Mapped[int]
    pierce: Mapped[bool]
    success: Mapped[int]

    charge: Mapped[int]
    radiation: Mapped[int]
    left: Mapped[bool]

    m2core_medarot_id: Mapped[int] = mapped_column(ForeignKey("m2core_medarot.id"))
    attribute_id: Mapped[int] = mapped_column(ForeignKey("attribute.id"))
    medapart_id: Mapped[int] = mapped_column(ForeignKey("medapart.id"), unique=True)
    m2core_skill_id: Mapped[int] = mapped_column(ForeignKey("m2core_skill.id"))
    m2core_action_id: Mapped[int] = mapped_column(ForeignKey("m2core_action.id"))

    m2core_skill: Mapped[M2CoreSkill] = relationship(back_populates="m2core_arms")
    m2core_action: Mapped[M2CoreAction] = relationship(back_populates="m2core_arms")
    attribute: Mapped[Attribute] = relationship(back_populates="m2core_arms")
    m2core_medarot: Mapped[M2CoreMedarot] = relationship(back_populates="m2core_arms")

    medapart: Mapped[Medapart] = relationship(back_populates="m2core_arm")

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "ingame_name": self.ingame_name,
            "part_number": self.part_number,
            "attribute_id": self.attribute_id,
            "m2core_medarot_id": self.m2core_medarot_id,
            "m2core_skill_id": self.m2core_skill_id,
            "m2core_action_id": self.m2core_action_id,
            "medapart_id": self.medapart_id,
        }
        return self._repr(**fields)
