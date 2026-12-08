from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatVersion(str, Enum):
    """The version of the file to write. The possible values are V0_11 and V0_12. The default is V0_12."""

    V0_11 = "V0_11"
    V0_12 = "V0_12"

    __str__ = str.__str__


FormatVersionOrStr: TypeAlias = Annotated[FormatVersion | str, open_enum_validator(FormatVersion)]
