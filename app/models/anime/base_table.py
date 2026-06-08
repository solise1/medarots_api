from pydantic.alias_generators import to_snake
from sqlalchemy.orm import declared_attr
from sqlmodel import SQLModel


class Base(SQLModel):
    """
    Base for models that belong to the Anime. It adds
    the module prefix and snake_case to the table name.
    """

    @declared_attr.directive
    @classmethod
    def __tablename__(cls) -> str:
        return "anime_" + to_snake(cls.__name__)
