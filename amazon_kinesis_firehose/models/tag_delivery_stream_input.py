from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagDeliveryStreamInput(SdkBaseModel):
    delivery_stream_name: str = Field(alias="DeliveryStreamName")
    """The name of the Firehose stream to which you want to add the tags."""

    tags: list[TagModel] = Field(alias="Tags")
    """A set of key-value pairs to use to create the tags."""


class TagDeliveryStreamInputDict(TypedDict):
    delivery_stream_name: str
    tags: list[TagModelDict]
