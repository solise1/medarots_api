from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel


class Attribute(BaseModel):
    __tablename__ = "attribute"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(30), index=True)
    japanese: Mapped[str] = mapped_column(String(30), index=True)
    english: Mapped[str | None] = mapped_column(String(30), index=True, nullable=True)

    # Missing M2Core relations here

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "name": self.name,
            "japanese": self.japanese,
            "english": self.english,
        }
        return self._repr(**fields)
