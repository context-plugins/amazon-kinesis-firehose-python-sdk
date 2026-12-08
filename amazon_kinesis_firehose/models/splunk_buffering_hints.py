from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SplunkBufferingHints(SdkBaseModel):
    interval_in_seconds: Optional[int] = Field(default=UNSET, alias="IntervalInSeconds")
    """Buffer incoming data for the specified period of time, in seconds, before delivering it to the destination. The
    default value is 60 (1 minute)."""

    size_in_mbs: Optional[int] = Field(default=UNSET, alias="SizeInMBs")
    """Buffer incoming data to the specified size, in MBs, before delivering it to the destination. The default value is
    5."""


class SplunkBufferingHintsDict(TypedDict):
    interval_in_seconds: NotRequired[int]
    size_in_mbs: NotRequired[int]
