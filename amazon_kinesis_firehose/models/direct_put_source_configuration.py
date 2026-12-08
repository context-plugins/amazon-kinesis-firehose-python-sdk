from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DirectPutSourceConfiguration(SdkBaseModel):
    throughput_hint_in_mbs: int = Field(alias="ThroughputHintInMBs")
    """The value that you configure for this parameter is for information purpose only and does not affect Firehose
    delivery throughput limit. You can use the Firehose Limits form to request a throughput limit increase."""


class DirectPutSourceConfigurationDict(TypedDict):
    throughput_hint_in_mbs: int
