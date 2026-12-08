from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3BackupModeIcebergDestinationConfiguration(str, Enum):
    """Describes how Firehose will backup records. Currently,S3 backup only supports FailedDataOnly."""

    FAILED_DATA_ONLY = "FailedDataOnly"
    ALL_DATA = "AllData"

    __str__ = str.__str__


S3BackupModeIcebergDestinationConfigurationOrStr: TypeAlias = Annotated[
    S3BackupModeIcebergDestinationConfiguration | str, open_enum_validator(S3BackupModeIcebergDestinationConfiguration)
]
