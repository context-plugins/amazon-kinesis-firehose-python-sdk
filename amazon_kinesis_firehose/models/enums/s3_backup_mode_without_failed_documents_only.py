from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3BackupModeWithoutFailedDocumentsOnly(str, Enum):
    """Describes how Firehose will backup records. Currently,Firehose only supports FailedDataOnly."""

    FAILED_DATA_ONLY = "FailedDataOnly"
    ALL_DATA = "AllData"

    __str__ = str.__str__


S3BackupModeWithoutFailedDocumentsOnlyOrStr: TypeAlias = Annotated[
    S3BackupModeWithoutFailedDocumentsOnly | str, open_enum_validator(S3BackupModeWithoutFailedDocumentsOnly)
]
