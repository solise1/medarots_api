from typing import TYPE_CHECKING, List

from sqlalchemy import Boolean, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base_model import BaseModel
from app.models.m2core.medapart_arm import M2CoreArm
from app.models.m2core.medapart_head import M2CoreHead

if TYPE_CHECKING:
    from app.models.m2core.medal import M2CoreMedal
    from app.models.skill import Skill


class M2CoreSkill(BaseModel):
    """
    Skills refer to the stat the Medapart uses to do an action, such as shooting,
    striking, defending, etc. Skills can be attacks. Every skill uses either Proximity
    or Remoteness, which is reflected in the proximity boolean.
    """

    __tablename__ = "m2core_skill"

    id: Mapped[int] = mapped_column(primary_key=True)

    ingame_name: Mapped[str] = mapped_column(String(30), index=True, unique=True)
    description: Mapped[str] = mapped_column(String(60))
    proximity: Mapped[bool] = mapped_column(Boolean, index=True)
    attack: Mapped[bool] = mapped_column(Boolean, index=True)

    skill_id: Mapped[int] = mapped_column(ForeignKey("skill.id"), unique=True)

    skill: Mapped[Skill] = relationship(back_populates="m2core_skill")

    m2core_medals: Mapped[List[M2CoreMedal]] = relationship(
        back_populates="m2core_skill"
    )
    m2core_arms: Mapped[List[M2CoreArm]] = relationship(back_populates="m2core_skill")
    m2core_heads: Mapped[List[M2CoreHead]] = relationship(back_populates="m2core_skill")

    def __repl__(self) -> str:
        fields = {
            "id": self.id,
            "ingame_name": self.ingame_name,
            "description": self.description,
            "proximity": self.proximity,
            "attack": self.attack,
            "skill_id": self.skill_id,
        }
        return self._repr(**fields)
