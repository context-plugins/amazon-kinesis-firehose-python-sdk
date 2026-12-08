from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3BackupModeDisabled(str, Enum):
    """The Amazon S3 backup mode. After you create a Firehose stream, you can update it to enable Amazon S3 backup if it
    is disabled. If backup is enabled, you can't update the Firehose stream to disable it."""

    DISABLED = "Disabled"
    ENABLED = "Enabled"

    __str__ = str.__str__


S3BackupModeDisabledOrStr: TypeAlias = Annotated[S3BackupModeDisabled | str, open_enum_validator(S3BackupModeDisabled)]
