from pydantic.alias_generators import to_snake
from sqlalchemy.orm import declared_attr
from sqlmodel import SQLModel


class Base(SQLModel):
    """
    Base for models that belong to Medarot 2 Core. It adds
    the module prefix and snake_case to the table name.
    """

    @declared_attr.directive
    @classmethod
    def __tablename__(cls) -> str:
        return "medarot2core_" + to_snake(cls.__name__)
