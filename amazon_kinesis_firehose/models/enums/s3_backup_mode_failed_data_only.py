from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3BackupModeFailedDataOnly(str, Enum):
    """Choose an S3 backup mode"""

    FAILED_DATA_ONLY = "FailedDataOnly"
    ALL_DATA = "AllData"

    __str__ = str.__str__


S3BackupModeFailedDataOnlyOrStr: TypeAlias = Annotated[
    S3BackupModeFailedDataOnly | str, open_enum_validator(S3BackupModeFailedDataOnly)
]
