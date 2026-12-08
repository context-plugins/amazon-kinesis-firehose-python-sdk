from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CompressionFormatVariantZivqhv(str, Enum):
    """The compression format. If no value is specified, the default is UNCOMPRESSED."""

    UNCOMPRESSED = "UNCOMPRESSED"
    GZIP = "GZIP"
    ZIP = "ZIP"
    SNAPPY = "Snappy"
    HADOOP_SNAPPY = "HADOOP_SNAPPY"

    __str__ = str.__str__


CompressionFormatVariantZivqhvOrStr: TypeAlias = Annotated[
    CompressionFormatVariantZivqhv | str, open_enum_validator(CompressionFormatVariantZivqhv)
]
