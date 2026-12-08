from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeMySql(str, Enum):
    """The type of database engine. This can be one of the following values. MySQL PostgreSQL Amazon Data Firehose is in
    preview release and is subject to change."""

    MY_SQL = "MySQL"
    POSTGRE_SQL = "PostgreSQL"

    __str__ = str.__str__


TypeMySqlOrStr: TypeAlias = Annotated[TypeMySql | str, open_enum_validator(TypeMySql)]
