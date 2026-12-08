from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListDeliveryStreamsOutput(SdkBaseModel):
    delivery_stream_names: list[str] = Field(alias="DeliveryStreamNames")
    """The names of the Firehose streams."""

    has_more_delivery_streams: bool = Field(alias="HasMoreDeliveryStreams")
    """Indicates whether there are more Firehose streams available to list."""


class ListDeliveryStreamsOutputDict(TypedDict):
    delivery_stream_names: list[str]
    has_more_delivery_streams: bool
