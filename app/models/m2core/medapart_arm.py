from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base_model import BaseModel


class M2CoreArm(BaseModel):
    __tablename__ = "m2core_arm"

    id: Mapped[int] = mapped_column(primary_key=True)

    # General Part fields
    part_number: Mapped[str] = mapped_column(String(6), nullable=False, unique=True)
    armor: Mapped[int]

    # General Weapon fields
    power: Mapped[int]
    pierce: Mapped[bool]
    success: Mapped[int]

    # Arm fields
    charge: Mapped[int]
    radiation: Mapped[int]
    left: Mapped[bool]

    # General FK
    m2core_attribute_id: Mapped[int] = mapped_column(ForeignKey("m2core_attribute.id"))
    m2core_medarot_id: Mapped[int] = mapped_column(ForeignKey("m2core_medarot.id"))
    medapart_id: Mapped[int] = mapped_column(ForeignKey("medapart.id"))

    # Weapon specific FK
    m2core_skill_id: Mapped[int] = mapped_column(ForeignKey("m2core_skill.id"))
    m2core_action_id: Mapped[int] = mapped_column(ForeignKey("m2core_action.id"))

    # Missing relations here

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "part_number": self.part_number,
            "m2core_attribute_id": self.m2core_attribute_id,
            "m2core_medarot_id": self.m2core_medarot_id,
            "m2core_skill_id": self.m2core_skill_id,
            "m2core_action_id": self.m2core_action_id,
            "medapart_id": self.medapart_id,
        }
        return self._repr(**fields)
