from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Connectivity(str, Enum):
    """The type of connectivity used to access the Amazon MSK cluster."""

    PUBLIC = "PUBLIC"
    PRIVATE = "PRIVATE"

    __str__ = str.__str__


ConnectivityOrStr: TypeAlias = Annotated[Connectivity | str, open_enum_validator(Connectivity)]
