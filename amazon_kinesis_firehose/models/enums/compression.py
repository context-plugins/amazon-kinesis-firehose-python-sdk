from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Compression(str, Enum):
    """The compression code to use over data blocks. The possible values are UNCOMPRESSED, SNAPPY, and GZIP, with the
    default being SNAPPY. Use SNAPPY for higher decompression speed. Use GZIP if the compression ratio is more important
    than speed."""

    UNCOMPRESSED = "UNCOMPRESSED"
    GZIP = "GZIP"
    SNAPPY = "SNAPPY"

    __str__ = str.__str__


CompressionOrStr: TypeAlias = Annotated[Compression | str, open_enum_validator(Compression)]
