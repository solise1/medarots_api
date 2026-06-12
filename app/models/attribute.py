from typing import TYPE_CHECKING, List

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.m2core.medal import M2CoreMedal
    from app.models.m2core.medapart_arm import M2CoreArm
    from app.models.m2core.medapart_head import M2CoreHead
    from app.models.m2core.medapart_legs import M2CoreLegs


class Attribute(BaseModel):
    __tablename__ = "attribute"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(30), index=True)
    japanese: Mapped[str] = mapped_column(String(30), index=True)
    english: Mapped[str | None] = mapped_column(String(30), index=True, nullable=True)

    m2core_medal: Mapped[M2CoreMedal] = relationship(back_populates="attribute")
    m2core_arms: Mapped[List[M2CoreArm]] = relationship(back_populates="attribute")
    m2core_heads: Mapped[List[M2CoreHead]] = relationship(back_populates="attribute")
    m2core_legs: Mapped[List[M2CoreLegs]] = relationship(back_populates="attribute")

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "name": self.name,
            "japanese": self.japanese,
            "english": self.english,
        }
        return self._repr(**fields)
