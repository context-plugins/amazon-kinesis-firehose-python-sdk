from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopDeliveryStreamEncryptionInput(SdkBaseModel):
    delivery_stream_name: str = Field(alias="DeliveryStreamName")
    """The name of the Firehose stream for which you want to disable server-side encryption (SSE)."""


class StopDeliveryStreamEncryptionInputDict(TypedDict):
    delivery_stream_name: str
