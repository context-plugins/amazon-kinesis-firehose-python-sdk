from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .record import Record, RecordDict


class PutRecordBatchInput(SdkBaseModel):
    delivery_stream_name: str = Field(alias="DeliveryStreamName")
    """The name of the Firehose stream."""

    records: list[Record] = Field(alias="Records")
    """One or more records."""


class PutRecordBatchInputDict(TypedDict):
    delivery_stream_name: str
    records: list[RecordDict]
