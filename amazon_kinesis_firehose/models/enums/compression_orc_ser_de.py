from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CompressionOrcSerDe(str, Enum):
    """The compression code to use over data blocks. The default is SNAPPY."""

    NONE = "NONE"
    ZLIB = "ZLIB"
    SNAPPY = "SNAPPY"

    __str__ = str.__str__


CompressionOrcSerDeOrStr: TypeAlias = Annotated[CompressionOrcSerDe | str, open_enum_validator(CompressionOrcSerDe)]
