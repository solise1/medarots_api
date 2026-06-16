from textwrap import shorten
from typing import TYPE_CHECKING, List

from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.medarot import Medarot


class Designer(BaseModel):
    """
    The wonderful people who have designed Medarots.
    """

    __tablename__ = "designer"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(30))
    japanese: Mapped[str | None] = mapped_column(String(30), nullable=True)
    bio: Mapped[str | None] = mapped_column(Text, nullable=True)

    medarots: Mapped[List[Medarot]] = relationship(back_populates="designer")

    def __repl__(self) -> str:
        bio = (
            None if self.bio is None else shorten(self.bio, width=15, placeholder="...")
        )
        fields = {
            "id": self.id,
            "name": self.name,
            "japanese": self.japanese,
            "bio": bio,
        }
        return self._repr(**fields)
