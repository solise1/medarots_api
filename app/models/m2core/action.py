from typing import TYPE_CHECKING, List

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel

if TYPE_CHECKING:
    from app.models.action import Action
    from app.models.m2core.medapart_arm import M2CoreArm
    from app.models.m2core.medapart_head import M2CoreHead


class M2CoreAction(BaseModel):
    """
    All Arms and Heads have an Action, which may or may not add a secondary effect. Secondary
    effects can be active (such as Anti-Air giving a huge boost against Flying Medarots), passive
    (such as CancelBomb, which makes the Medarot immune to Missile or Napalm attacks) or both
    (like Break Form, which can be used actively to remove the opponent's traps and passively
    makes the Medarot immune to Traps).
    """

    __tablename__ = "m2core_action"

    id: Mapped[int] = mapped_column(primary_key=True)

    ingame_name: Mapped[str] = mapped_column(String(30), index=True, unique=True)

    description: Mapped[str] = mapped_column(String(60), nullable=False)
    active_effect: Mapped[str | None] = mapped_column(String(60), nullable=True)
    passive_effect: Mapped[str | None] = mapped_column(String(60), nullable=True)

    action_id: Mapped[int] = mapped_column(ForeignKey("action.id"), unique=True)

    action: Mapped[Action] = relationship(back_populates="m2core_action")

    m2core_arms: Mapped[List[M2CoreArm]] = relationship(back_populates="m2core_action")
    m2core_heads: Mapped[List[M2CoreHead]] = relationship(
        back_populates="m2core_action"
    )

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "ingame_name": self.ingame_name,
            "description": self.description,
            "active_effect": self.active_effect,
            "passive_effect": self.passive_effect,
            "action_id": self.action_id,
        }
        return self._repr(**fields)
