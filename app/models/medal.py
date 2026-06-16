from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.m2core.medal import M2CoreMedal


class Medal(BaseModel):
    """
    Contains data shared by Medals across different games and the Anime.
    """

    __tablename__ = "medal"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(30), index=True)
    japanese: Mapped[str] = mapped_column(String(30), index=True)
    english: Mapped[str | None] = mapped_column(String(30), index=True, nullable=True)

    medal: Mapped[M2CoreMedal] = relationship(back_populates="m2core_medal")

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "name": self.name,
            "japanese": self.japanese,
            "english": self.english,
        }
        return self._repr(**fields)
