from typing import Any, Dict

from sqlalchemy.orm.exc import DetachedInstanceError

from app.db.session import Base as _Base


class BaseModel(_Base):
    """
    BaseModel snippet from https://stackoverflow.com/a/55749579

    It simply implements a helper to make __repr__ more readable and less tedious.
    """

    def _repr(self, **fields: Dict[str, Any]) -> str:
        field_strings = []
        at_least_one_attached_attribute = False
        for key, field in fields.items():
            try:
                field_strings.append(f"{key}={field!r}")
            except DetachedInstanceError:
                field_strings.append(f"{key}=DetachedInstanceError")
            else:
                at_least_one_attached_attribute = True
        if at_least_one_attached_attribute:
            return f"<{self.__class__.__name__}({','.join(field_strings)})>"
        return f"<{self.__class__.__name__} {id(self)}>"
