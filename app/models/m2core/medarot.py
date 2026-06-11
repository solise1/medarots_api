from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel
from app.models.medarot import Medarot


class M2CoreMedarot(BaseModel):
    __tablename__ = "m2core_medarot"

    id: Mapped[int] = mapped_column(primary_key=True)
    model_number: Mapped[str] = mapped_column(String(5), nullable=False, unique=True)

    medarot_id: Mapped[int] = mapped_column(ForeignKey("medarot.id"))

    medarot: Mapped[Medarot] = relationship(back_populates="m2core_medarot")

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "model_number": self.model_number,
            "medarot_id": self.medarot_id,
        }
        return self._repr(**fields)
