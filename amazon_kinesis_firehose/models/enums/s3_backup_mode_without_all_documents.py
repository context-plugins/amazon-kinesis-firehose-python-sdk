from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3BackupModeWithoutAllDocuments(str, Enum):
    """You can update a Firehose stream to enable Amazon S3 backup if it is disabled. If backup is enabled, you can't
    update the Firehose stream to disable it."""

    DISABLED = "Disabled"
    ENABLED = "Enabled"

    __str__ = str.__str__


S3BackupModeWithoutAllDocumentsOrStr: TypeAlias = Annotated[
    S3BackupModeWithoutAllDocuments | str, open_enum_validator(S3BackupModeWithoutAllDocuments)
]
