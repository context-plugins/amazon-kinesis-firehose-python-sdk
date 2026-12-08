from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RequestedBy(str, Enum):
    """The principal that sent the request to take the current snapshot on the table. Amazon Data Firehose is in preview
    release and is subject to change."""

    USER = "USER"
    FIREHOSE = "FIREHOSE"

    __str__ = str.__str__


RequestedByOrStr: TypeAlias = Annotated[RequestedBy | str, open_enum_validator(RequestedBy)]
