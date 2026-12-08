from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PartitionField(SdkBaseModel):
    source_name: str = Field(alias="SourceName")
    """The column name to be configured in partition spec. Amazon Data Firehose is in preview release and is subject to
    change."""


class PartitionFieldDict(TypedDict):
    source_name: str
