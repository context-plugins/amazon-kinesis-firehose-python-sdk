from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.delivery_stream_type_list_delivery_streams_input import DeliveryStreamTypeListDeliveryStreamsInputOrStr


class ListDeliveryStreamsInput(SdkBaseModel):
    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of Firehose streams to list. The default value is 10."""

    delivery_stream_type: Optional[DeliveryStreamTypeListDeliveryStreamsInputOrStr] = Field(
        default=UNSET, alias="DeliveryStreamType"
    )
    """The Firehose stream type. This can be one of the following values: DirectPut: Provider applications access the
    Firehose stream directly. KinesisStreamAsSource: The Firehose stream uses a Kinesis data stream as a source. This
    parameter is optional. If this parameter is omitted, Firehose streams of all types are returned."""

    exclusive_start_delivery_stream_name: Optional[str] = Field(default=UNSET, alias="ExclusiveStartDeliveryStreamName")
    """The list of Firehose streams returned by this call to ListDeliveryStreams will start with the Firehose stream
    whose name comes alphabetically immediately after the name you specify in ExclusiveStartDeliveryStreamName."""


class ListDeliveryStreamsInputDict(TypedDict):
    limit: NotRequired[int]
    delivery_stream_type: NotRequired[DeliveryStreamTypeListDeliveryStreamsInputOrStr]
    exclusive_start_delivery_stream_name: NotRequired[str]
