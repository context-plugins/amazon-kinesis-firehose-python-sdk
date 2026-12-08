from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .put_record_batch_response_entry import PutRecordBatchResponseEntry, PutRecordBatchResponseEntryDict


class PutRecordBatchOutput(SdkBaseModel):
    failed_put_count: int = Field(alias="FailedPutCount")
    """The number of records that might have failed processing. This number might be greater than 0 even if the
    PutRecordBatch call succeeds. Check FailedPutCount to determine whether there are records that you need to
    resend."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """Indicates whether server-side encryption (SSE) was enabled during this operation."""

    request_responses: list[PutRecordBatchResponseEntry] = Field(alias="RequestResponses")
    """The results array. For each record, the index of the response element is the same as the index used in the
    request array."""


class PutRecordBatchOutputDict(TypedDict):
    failed_put_count: int
    encrypted: NotRequired[bool]
    request_responses: list[PutRecordBatchResponseEntryDict]
