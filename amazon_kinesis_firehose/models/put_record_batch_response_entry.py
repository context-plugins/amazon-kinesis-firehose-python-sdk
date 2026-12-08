from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutRecordBatchResponseEntry(SdkBaseModel):
    record_id: Optional[str] = Field(default=UNSET, alias="RecordId")
    """The ID of the record."""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The error code for an individual record result."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The error message for an individual record result."""


class PutRecordBatchResponseEntryDict(TypedDict):
    record_id: NotRequired[str]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
