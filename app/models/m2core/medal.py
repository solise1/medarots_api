from sqlmodel import Field

from app.models.m2core.base_table import Base


class Medal(Base, table=True):
    """
    Most Medals have an attribute and a compatibility_bonus when its attribute matches the
    Medaparts'. There are some exceptions, like the Cat Medal, which would have a
    compatibility_bonus of 0 and an attribute_id of None.

    Additionally they have a skill_id which represents the Target/Aim, which indicate what
    Medaparts the Medarot will target first. For example, Kabuto targets Strike parts.

    The field is simply called skill_id for convention, but for a frontend the skill there
    should probably be called Target or Aim.
    """

    id: int | None = Field(default=None, primary_key=True)

    compatibility_bonus: int = Field(default=0)

    attribute_id: int | None = Field(foreign_key="m2core_attribute.id", nullable=True)
    skill_id: int = Field(foreign_key="m2core_skill.id")
    medal_id: int = Field(foreign_key="medal.id", nullable=False)
