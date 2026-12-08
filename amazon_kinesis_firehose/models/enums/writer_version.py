from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WriterVersion(str, Enum):
    """Indicates the version of row format to output. The possible values are V1 and V2. The default is V1."""

    V1 = "V1"
    V2 = "V2"

    __str__ = str.__str__


WriterVersionOrStr: TypeAlias = Annotated[WriterVersion | str, open_enum_validator(WriterVersion)]
