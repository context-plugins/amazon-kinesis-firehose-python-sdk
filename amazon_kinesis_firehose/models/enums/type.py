from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The type of processor."""

    RECORD_DE_AGGREGATION = "RecordDeAggregation"
    DECOMPRESSION = "Decompression"
    CLOUD_WATCH_LOG_PROCESSING = "CloudWatchLogProcessing"
    LAMBDA = "Lambda"
    METADATA_EXTRACTION = "MetadataExtraction"
    APPEND_DELIMITER_TO_RECORD = "AppendDelimiterToRecord"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
