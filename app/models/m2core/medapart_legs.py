from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.attribute import Attribute
from app.models.base_model import BaseModel
from app.models.m2core.leg_type import M2CoreLegType
from app.models.m2core.medarot import M2CoreMedarot
from app.models.medapart import Medapart


class M2CoreLegs(BaseModel):
    __tablename__ = "m2core_legs"

    id: Mapped[int] = mapped_column(primary_key=True)

    # General Part fields
    part_number: Mapped[str] = mapped_column(String(6), nullable=False, unique=True)
    armor: Mapped[int]

    # Leg specific Fields
    propulsion: Mapped[int]
    evasion: Mapped[int]
    defense: Mapped[int]
    proximity: Mapped[int]
    remoteness: Mapped[int]

    # General FK
    m2core_medarot_id: Mapped[int] = mapped_column(ForeignKey("m2core_medarot.id"))
    attribute_id: Mapped[int] = mapped_column(ForeignKey("attribute.id"))
    medapart_id: Mapped[int] = mapped_column(ForeignKey("medapart.id"))

    # Leg specific FK
    m2core_leg_type_id: Mapped[int] = mapped_column(ForeignKey("m2core_leg_type.id"))

    # Relations
    m2core_leg_type: Mapped[M2CoreLegType] = relationship(back_populates="m2core_arm")
    attribute: Mapped[Attribute] = relationship(back_populates="m2core_arm")
    m2core_medarot: Mapped[M2CoreMedarot] = relationship(back_populates="m2core_arm")
    medapart: Mapped[Medapart] = relationship(back_populates="m2core_arm")

    __mapper_args__ = {"polymorphic_identity": "legs"}

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "part_number": self.part_number,
            "attribute_id": self.attribute_id,
            "m2core_medarot_id": self.m2core_medarot_id,
            "m2core_leg_type_id": self.m2core_leg_type_id,
            "medapart_id": self.medapart_id,
        }
        return self._repr(**fields)
