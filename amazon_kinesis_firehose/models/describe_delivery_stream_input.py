from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeDeliveryStreamInput(SdkBaseModel):
    delivery_stream_name: str = Field(alias="DeliveryStreamName")
    """The name of the Firehose stream."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The limit on the number of destinations to return. You can have one destination per Firehose stream."""

    exclusive_start_destination_id: Optional[str] = Field(default=UNSET, alias="ExclusiveStartDestinationId")
    """The ID of the destination to start returning the destination information. Firehose supports one destination per
    Firehose stream."""


class DescribeDeliveryStreamInputDict(TypedDict):
    delivery_stream_name: str
    limit: NotRequired[int]
    exclusive_start_destination_id: NotRequired[str]
