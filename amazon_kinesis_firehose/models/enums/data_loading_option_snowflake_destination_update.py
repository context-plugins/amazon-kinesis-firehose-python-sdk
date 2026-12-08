from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataLoadingOptionSnowflakeDestinationUpdate(str, Enum):
    """JSON keys mapped to table column names or choose to split the JSON payload where content is mapped to a record
    content column and source metadata is mapped to a record metadata column."""

    JSON_MAPPING = "JSON_MAPPING"
    VARIANT_CONTENT_MAPPING = "VARIANT_CONTENT_MAPPING"
    VARIANT_CONTENT_AND_METADATA_MAPPING = "VARIANT_CONTENT_AND_METADATA_MAPPING"

    __str__ = str.__str__


DataLoadingOptionSnowflakeDestinationUpdateOrStr: TypeAlias = Annotated[
    DataLoadingOptionSnowflakeDestinationUpdate | str, open_enum_validator(DataLoadingOptionSnowflakeDestinationUpdate)
]
