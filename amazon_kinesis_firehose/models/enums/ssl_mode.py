from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SslMode(str, Enum):
    """The mode to enable or disable SSL when Firehose connects to the database endpoint. Amazon Data Firehose is in
    preview release and is subject to change."""

    DISABLED = "Disabled"
    ENABLED = "Enabled"

    __str__ = str.__str__


SslModeOrStr: TypeAlias = Annotated[SslMode | str, open_enum_validator(SslMode)]
