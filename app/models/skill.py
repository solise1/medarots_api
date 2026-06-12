from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.m2core.skill import M2CoreSkill


class Skill(BaseModel):
    """
    Skills refer to the stat the Medapart uses to do an action.
    """

    __tablename__ = "skill"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(30), index=True)
    japanese: Mapped[str] = mapped_column(String(30), index=True)
    english: Mapped[str] = mapped_column(String(30), index=True)

    m2core_skill: Mapped[M2CoreSkill] = relationship(back_populates="skill")

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "name": self.name,
            "japanese": self.japanese,
            "english": self.english,
        }
        return self._repr(**fields)
