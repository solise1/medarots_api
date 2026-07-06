from typing import TYPE_CHECKING, List

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.leg_type import LegType
    from app.models.m2core.medapart_legs import M2CoreLegs


class M2CoreLegType(BaseModel):
    __tablename__ = "m2core_leg_type"

    id: Mapped[int] = mapped_column(primary_key=True)

    ingame_name: Mapped[str] = mapped_column(String(30), index=True, unique=True)
    description: Mapped[str] = mapped_column(String(60), nullable=False)

    leg_type_id: Mapped[int] = mapped_column(ForeignKey("leg_type.id"), unique=True)

    leg_type: Mapped[LegType] = relationship(back_populates="m2core_leg_type")

    m2core_legs: Mapped[List[M2CoreLegs]] = relationship(
        back_populates="m2core_leg_type"
    )

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "ingame_name": self.ingame_name,
            "description": self.description,
            "leg_type_id": self.leg_type_id,
        }
        return self._repr(**fields)
