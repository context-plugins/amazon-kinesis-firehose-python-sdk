from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3BackupModeSnowflakeDestinationUpdate(str, Enum):
    """Choose an S3 backup mode. Once you set the mode as AllData, you can not change it to FailedDataOnly."""

    FAILED_DATA_ONLY = "FailedDataOnly"
    ALL_DATA = "AllData"

    __str__ = str.__str__


S3BackupModeSnowflakeDestinationUpdateOrStr: TypeAlias = Annotated[
    S3BackupModeSnowflakeDestinationUpdate | str, open_enum_validator(S3BackupModeSnowflakeDestinationUpdate)
]
