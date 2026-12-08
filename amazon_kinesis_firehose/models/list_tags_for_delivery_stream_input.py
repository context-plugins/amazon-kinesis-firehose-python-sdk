from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForDeliveryStreamInput(SdkBaseModel):
    delivery_stream_name: str = Field(alias="DeliveryStreamName")
    """The name of the Firehose stream whose tags you want to list."""

    exclusive_start_tag_key: Optional[str] = Field(default=UNSET, alias="ExclusiveStartTagKey")
    """The key to use as the starting point for the list of tags. If you set this parameter, ListTagsForDeliveryStream
    gets all tags that occur after ExclusiveStartTagKey."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The number of tags to return. If this number is less than the total number of tags associated with the Firehose
    stream, HasMoreTags is set to true in the response. To list additional tags, set ExclusiveStartTagKey to the last
    key in the response."""


class ListTagsForDeliveryStreamInputDict(TypedDict):
    delivery_stream_name: str
    exclusive_start_tag_key: NotRequired[str]
    limit: NotRequired[int]
