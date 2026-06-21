from typing import TYPE_CHECKING, List

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.m2core.medapart_arm import M2CoreArm
    from app.models.m2core.medapart_head import M2CoreHead
    from app.models.m2core.medapart_legs import M2CoreLegs
    from app.models.medarot import Medarot


class M2CoreMedarot(BaseModel):
    __tablename__ = "m2core_medarot"

    id: Mapped[int] = mapped_column(primary_key=True)

    ingame_name: Mapped[str] = mapped_column(String(30), index=True, unique=True)
    model_number: Mapped[str] = mapped_column(String(5), nullable=False, unique=True)

    medarot_id: Mapped[int] = mapped_column(ForeignKey("medarot.id"), unique=True)

    medarot: Mapped[Medarot] = relationship(back_populates="m2core_medarot")
    m2core_head: Mapped[M2CoreHead] = relationship(back_populates="m2core_medarot")
    m2core_legs: Mapped[M2CoreLegs] = relationship(back_populates="m2core_medarot")

    m2core_arms: Mapped[List[M2CoreArm]] = relationship(back_populates="m2core_medarot")

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "ingame_name": self.ingame_name,
            "model_number": self.model_number,
            "medarot_id": self.medarot_id,
        }
        return self._repr(**fields)
