from sqlalchemy.orm import Mapped, mapped_column

from app.models.base_model import BaseModel


class Medarot(BaseModel):
    __tablename__ = "anime_medarot"

    id: Mapped[int] = mapped_column(primary_key=True)
    model_number: Mapped[str] = mapped_column(index=True)
