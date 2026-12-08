from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DirectPutSourceDescription(SdkBaseModel):
    throughput_hint_in_mbs: Optional[int] = Field(default=UNSET, alias="ThroughputHintInMBs")
    """The value that you configure for this parameter is for information purpose only and does not affect Firehose
    delivery throughput limit. You can use the Firehose Limits form to request a throughput limit increase."""


class DirectPutSourceDescriptionDict(TypedDict):
    throughput_hint_in_mbs: NotRequired[int]
