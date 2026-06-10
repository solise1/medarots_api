from sqlmodel import Field

from app.models.m2core.base_table import Base


class Skill(Base, table=True):
    """
    Skills refer to the stat the Medapart uses to do an action, such as shooting,
    striking, defending, etc. Skills can be attacks. Every skill uses either Proximity
    or Remoteness, which is reflected in the proximity boolean.
    """

    id: int | None = Field(default=None, primary_key=True)
    description: str
    proximity: bool
    attack: bool

    skill_id: int = Field(foreign_key="skill.id", nullable=False)
