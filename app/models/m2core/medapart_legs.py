from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.m2core.attribute import M2CoreAttribute
    from app.models.m2core.leg_type import M2CoreLegType
    from app.models.m2core.medarot import M2CoreMedarot
    from app.models.medapart import Medapart


class M2CoreLegs(BaseModel):
    __tablename__ = "m2core_legs"

    id: Mapped[int] = mapped_column(primary_key=True)

    ingame_name: Mapped[str] = mapped_column(String(30), index=True, unique=True)
    part_number: Mapped[str] = mapped_column(String(6), nullable=False, unique=True)
    armor: Mapped[int]

    propulsion: Mapped[int]
    evasion: Mapped[int]
    defense: Mapped[int]
    proximity: Mapped[int]
    remoteness: Mapped[int]

    medapart_id: Mapped[int] = mapped_column(ForeignKey("medapart.id"), unique=True)

    m2core_medarot_id: Mapped[int] = mapped_column(ForeignKey("m2core_medarot.id"))
    m2core_leg_type_id: Mapped[int] = mapped_column(ForeignKey("m2core_leg_type.id"))
    m2core_attribute_id: Mapped[int] = mapped_column(ForeignKey("m2core_attribute.id"))

    m2core_leg_type: Mapped[M2CoreLegType] = relationship(back_populates="m2core_legs")
    m2core_attribute: Mapped[M2CoreAttribute] = relationship(
        back_populates="m2core_legs"
    )

    m2core_medarot: Mapped[M2CoreMedarot] = relationship(back_populates="m2core_legs")
    medapart: Mapped[Medapart] = relationship(back_populates="m2core_legs")

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "ingame_name": self.ingame_name,
            "part_number": self.part_number,
            "m2core_attribute_id": self.m2core_attribute_id,
            "m2core_medarot_id": self.m2core_medarot_id,
            "m2core_leg_type_id": self.m2core_leg_type_id,
            "medapart_id": self.medapart_id,
        }
        return self._repr(**fields)
