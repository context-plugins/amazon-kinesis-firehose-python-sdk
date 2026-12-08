from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HiveJsonSerDe(SdkBaseModel):
    timestamp_formats: Optional[list[str]] = Field(default=UNSET, alias="TimestampFormats")
    """Indicates how you want Firehose to parse the date and timestamps that may be present in your input data JSON. To
    specify these format strings, follow the pattern syntax of JodaTime's DateTimeFormat format strings. For more
    information, see Class DateTimeFormat. You can also use the special value millis to parse timestamps in epoch
    milliseconds. If you don't specify a format, Firehose uses java.sql.Timestamp::valueOf by default."""


class HiveJsonSerDeDict(TypedDict):
    timestamp_formats: NotRequired[list[str]]
