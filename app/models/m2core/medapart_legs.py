from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base_model import BaseModel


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
    m2core_attribute_id: Mapped[int] = mapped_column(ForeignKey("m2core_attribute.id"))
    m2core_medarot_id: Mapped[int] = mapped_column(ForeignKey("m2core_medarot.id"))
    medapart_id: Mapped[int] = mapped_column(ForeignKey("medapart.id"))

    # Leg specific FK
    m2core_leg_type_id: Mapped[int] = mapped_column(ForeignKey("m2core_leg_type.id"))

    # Missing relations here

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "part_number": self.part_number,
            "m2core_attribute_id": self.m2core_attribute_id,
            "m2core_medarot_id": self.m2core_medarot_id,
            "m2core_leg_type_id": self.m2core_leg_type_id,
            "medapart_id": self.medapart_id,
        }
        return self._repr(**fields)
