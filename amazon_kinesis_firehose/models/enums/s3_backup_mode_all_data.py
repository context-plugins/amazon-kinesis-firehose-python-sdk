from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3BackupModeAllData(str, Enum):
    """Describes the S3 bucket backup options for the data that Kinesis Firehose delivers to the HTTP endpoint
    destination. You can back up all documents (AllData) or only the documents that Firehose could not deliver to the
    specified HTTP endpoint destination (FailedDataOnly)."""

    FAILED_DATA_ONLY = "FailedDataOnly"
    ALL_DATA = "AllData"

    __str__ = str.__str__


S3BackupModeAllDataOrStr: TypeAlias = Annotated[S3BackupModeAllData | str, open_enum_validator(S3BackupModeAllData)]
