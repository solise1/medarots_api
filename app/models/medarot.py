from typing import TYPE_CHECKING, List

from sqlalchemy import Boolean, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.designer import Designer
    from app.models.m2core.medarot import M2CoreMedarot
    from app.models.medapart import Medapart


class Medarot(BaseModel):
    """
    Contains data shared by Medarots across different games and the Anime.
    """

    __tablename__ = "medarot"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    name: Mapped[str] = mapped_column(
        String(30), unique=True, nullable=False, index=True
    )
    japanese: Mapped[str] = mapped_column(
        String(30), unique=True, nullable=False, index=True
    )
    english: Mapped[str | None] = mapped_column(
        String(30), unique=True, nullable=True, index=True
    )

    male: Mapped[bool] = mapped_column(Boolean, nullable=False, index=True)
    motif: Mapped[str] = mapped_column(String(30))
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    designer_id: Mapped[int | None] = mapped_column(
        ForeignKey("designer.id"), nullable=True
    )

    designer: Mapped[Designer] = relationship(back_populates="medarots")
    medaparts: Mapped[List[Medapart]] = relationship(back_populates="medarot")
    m2core_medarot: Mapped[M2CoreMedarot] = relationship(back_populates="medarot")

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "name": self.name,
            "japanese": self.japanese,
            "english": self.english,
        }
        return self._repr(**fields)
