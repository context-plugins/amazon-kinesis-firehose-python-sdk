from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutRecordOutput(SdkBaseModel):
    record_id: str = Field(alias="RecordId")
    """The ID of the record."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """Indicates whether server-side encryption (SSE) was enabled during this operation."""


class PutRecordOutputDict(TypedDict):
    record_id: str
    encrypted: NotRequired[bool]
