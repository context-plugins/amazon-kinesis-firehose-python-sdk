from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BufferingHints(SdkBaseModel):
    size_in_mbs: Optional[int] = Field(default=UNSET, alias="SizeInMBs")
    """Buffer incoming data to the specified size, in MiBs, before delivering it to the destination. The default value
    is 5. This parameter is optional but if you specify a value for it, you must also specify a value for
    IntervalInSeconds, and vice versa. We recommend setting this parameter to a value greater than the amount of data
    you typically ingest into the Firehose stream in 10 seconds. For example, if you typically ingest data at 1 MiB/sec,
    the value should be 10 MiB or higher."""

    interval_in_seconds: Optional[int] = Field(default=UNSET, alias="IntervalInSeconds")
    """Buffer incoming data for the specified period of time, in seconds, before delivering it to the destination. The
    default value is 300. This parameter is optional but if you specify a value for it, you must also specify a value
    for SizeInMBs, and vice versa."""


class BufferingHintsDict(TypedDict):
    size_in_mbs: NotRequired[int]
    interval_in_seconds: NotRequired[int]
