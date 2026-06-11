from sqlalchemy import Boolean, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel
from app.models.medarot import Medarot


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

    # Add m2core medaparts with a polymorphic relationship, prolly using a type column here

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "name": self.name,
            "japanese": self.japanese,
            "english": self.english,
        }
        return self._repr(**fields)
