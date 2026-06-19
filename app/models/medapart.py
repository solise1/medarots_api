from typing import TYPE_CHECKING

from sqlalchemy import Boolean, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.m2core import M2CoreArm, M2CoreHead, M2CoreLegs
    from app.models.medarot import Medarot

    M2CoreMedapart = M2CoreArm | M2CoreHead | M2CoreLegs


class Medapart(BaseModel):
    """
    Contains data shared by Medaparts across different games and the Anime.
    """

    __tablename__ = "medapart"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(30), index=True)
    japanese: Mapped[str] = mapped_column(String(30), index=True)
    english: Mapped[str] = mapped_column(String(30), index=True)
    male: Mapped[bool] = mapped_column(Boolean, nullable=False, index=True)

    medarot_id: Mapped[int] = mapped_column(ForeignKey("medarot.id"), nullable=False)

    medarot: Mapped[Medarot] = relationship(back_populates="medaparts")

    type: Mapped[str]

    m2core_arm: Mapped[M2CoreArm | None] = relationship(back_populates="medapart")
    m2core_head: Mapped[M2CoreHead | None] = relationship(back_populates="medapart")
    m2core_legs: Mapped[M2CoreLegs | None] = relationship(back_populates="medapart")

    @property
    def m2core_part(self):
        match self.type:
            case "arm":
                return self.m2core_arm
            case "head":
                return self.m2core_head
            case "legs":
                return self.m2core_legs

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "name": self.name,
            "japanese": self.japanese,
            "english": self.english,
        }
        return self._repr(**fields)
