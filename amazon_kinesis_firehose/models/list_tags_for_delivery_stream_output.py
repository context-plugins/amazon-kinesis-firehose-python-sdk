from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ListTagsForDeliveryStreamOutput(SdkBaseModel):
    tags: list[TagModel] = Field(alias="Tags")
    """A list of tags associated with DeliveryStreamName, starting with the first tag after ExclusiveStartTagKey and up
    to the specified Limit."""

    has_more_tags: bool = Field(alias="HasMoreTags")
    """If this is true in the response, more tags are available. To list the remaining tags, set ExclusiveStartTagKey to
    the key of the last tag returned and call ListTagsForDeliveryStream again."""


class ListTagsForDeliveryStreamOutputDict(TypedDict):
    tags: list[TagModelDict]
    has_more_tags: bool
