from typing import TYPE_CHECKING, List

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.attribute import Attribute
    from app.models.m2core.medapart_arm import M2CoreArm
    from app.models.m2core.medapart_head import M2CoreHead
    from app.models.m2core.medapart_legs import M2CoreLegs
    from app.models.medal import M2CoreMedal


class M2CoreAttribute(BaseModel):
    __tablename__ = "m2core_attribute"

    id: Mapped[int] = mapped_column(primary_key=True)

    ingame_name: Mapped[str] = mapped_column(String(30), index=True, unique=True)

    attribute_id: Mapped[int | None] = mapped_column(
        ForeignKey("attribute.id"), nullable=True
    )

    attribute: Mapped[Attribute] = relationship(back_populates="m2core_attribute")

    m2core_medal: Mapped[M2CoreMedal] = relationship(back_populates="m2core_attribute")
    m2core_arms: Mapped[List[M2CoreArm]] = relationship(
        back_populates="m2core_attribute"
    )
    m2core_heads: Mapped[List[M2CoreHead]] = relationship(
        back_populates="m2core_attribute"
    )
    m2core_legs: Mapped[List[M2CoreLegs]] = relationship(
        back_populates="m2core_attribute"
    )

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "ingame_name": self.ingame_name,
            "attribute_id": self.attribute_id,
        }
        return self._repr(**fields)
