from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.m2core.attribute import M2CoreAttribute


class Attribute(BaseModel):
    __tablename__ = "attribute"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(30), index=True)
    japanese: Mapped[str] = mapped_column(String(30), index=True)

    m2core_attribute: Mapped[M2CoreAttribute] = relationship(back_populates="attribute")

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "name": self.name,
            "japanese": self.japanese,
        }
        return self._repr(**fields)
