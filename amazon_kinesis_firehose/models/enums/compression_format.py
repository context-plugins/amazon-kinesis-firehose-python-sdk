from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CompressionFormat(str, Enum):
    """The compression format. If no value is specified, the default is UNCOMPRESSED. The compression formats SNAPPY or
    ZIP cannot be specified for Amazon Redshift destinations because they are not supported by the Amazon Redshift COPY
    operation that reads from the S3 bucket."""

    UNCOMPRESSED = "UNCOMPRESSED"
    GZIP = "GZIP"
    ZIP = "ZIP"
    SNAPPY = "Snappy"
    HADOOP_SNAPPY = "HADOOP_SNAPPY"

    __str__ = str.__str__


CompressionFormatOrStr: TypeAlias = Annotated[CompressionFormat | str, open_enum_validator(CompressionFormat)]
