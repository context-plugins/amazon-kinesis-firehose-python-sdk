from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagDeliveryStreamInput(SdkBaseModel):
    delivery_stream_name: str = Field(alias="DeliveryStreamName")
    """The name of the Firehose stream."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of tag keys. Each corresponding tag is removed from the delivery stream."""


class UntagDeliveryStreamInputDict(TypedDict):
    delivery_stream_name: str
    tag_keys: list[str]
