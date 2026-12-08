from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3BackupModeEnabled(str, Enum):
    """The Amazon S3 backup mode."""

    DISABLED = "Disabled"
    ENABLED = "Enabled"

    __str__ = str.__str__


S3BackupModeEnabledOrStr: TypeAlias = Annotated[S3BackupModeEnabled | str, open_enum_validator(S3BackupModeEnabled)]
