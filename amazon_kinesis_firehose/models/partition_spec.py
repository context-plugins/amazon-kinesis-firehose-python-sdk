from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .partition_field import PartitionField, PartitionFieldDict


class PartitionSpec(SdkBaseModel):
    identity: Optional[list[PartitionField]] = Field(default=UNSET, alias="Identity")
    """List of identity transforms that performs an identity transformation. The transform takes the source value, and
    does not modify it. Result type is the source type. Amazon Data Firehose is in preview release and is subject to
    change."""


class PartitionSpecDict(TypedDict):
    identity: NotRequired[list[PartitionFieldDict]]
