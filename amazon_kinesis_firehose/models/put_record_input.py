from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .record import Record, RecordDict


class PutRecordInput(SdkBaseModel):
    delivery_stream_name: str = Field(alias="DeliveryStreamName")
    """The name of the Firehose stream."""

    record: Record = Field(alias="Record")


class PutRecordInputDict(TypedDict):
    delivery_stream_name: str
    record: RecordDict
