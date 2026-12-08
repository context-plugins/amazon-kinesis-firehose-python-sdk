from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateDeliveryStreamOutput(SdkBaseModel):
    delivery_stream_arn: Optional[str] = Field(default=UNSET, alias="DeliveryStreamARN")
    """The ARN of the Firehose stream."""


class CreateDeliveryStreamOutputDict(TypedDict):
    delivery_stream_arn: NotRequired[str]
