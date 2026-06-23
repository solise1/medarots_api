from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.m2core.action import M2CoreAction
    from app.models.m2core.attribute import M2CoreAttribute
    from app.models.m2core.medarot import M2CoreMedarot
    from app.models.m2core.skill import M2CoreSkill
    from app.models.medapart import Medapart


class M2CoreHead(BaseModel):
    __tablename__ = "m2core_head"

    id: Mapped[int] = mapped_column(primary_key=True)

    ingame_name: Mapped[str] = mapped_column(String(30), index=True, unique=True)
    part_number: Mapped[str] = mapped_column(String(6), nullable=False, unique=True)
    armor: Mapped[int]

    power: Mapped[int]
    pierce: Mapped[bool]
    success: Mapped[int]

    uses: Mapped[int]

    medapart_id: Mapped[int] = mapped_column(ForeignKey("medapart.id"), unique=True)

    m2core_medarot_id: Mapped[int] = mapped_column(ForeignKey("m2core_medarot.id"))
    m2core_skill_id: Mapped[int] = mapped_column(ForeignKey("m2core_skill.id"))
    m2core_action_id: Mapped[int] = mapped_column(ForeignKey("m2core_action.id"))
    m2core_attribute_id: Mapped[int] = mapped_column(ForeignKey("m2core_attribute.id"))

    m2core_medarot: Mapped[M2CoreMedarot] = relationship(back_populates="m2core_heads")
    m2core_skill: Mapped[M2CoreSkill] = relationship(back_populates="m2core_heads")
    m2core_action: Mapped[M2CoreAction] = relationship(back_populates="m2core_heads")
    m2core_attribute: Mapped[M2CoreAttribute] = relationship(
        back_populates="m2core_heads"
    )

    m2core_medarot: Mapped[M2CoreMedarot] = relationship(back_populates="m2core_head")
    medapart: Mapped[Medapart] = relationship(back_populates="m2core_head")

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "ingame_name": self.ingame_name,
            "part_number": self.part_number,
            "m2core_attribute_id": self.m2core_attribute_id,
            "m2core_medarot_id": self.m2core_medarot_id,
            "m2core_skill_id": self.m2core_skill_id,
            "m2core_action_id": self.m2core_action_id,
            "medapart_id": self.medapart_id,
        }
        return self._repr(**fields)
