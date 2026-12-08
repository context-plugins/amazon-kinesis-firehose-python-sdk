from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.requested_by import RequestedByOrStr
from .enums.status import StatusOrStr
from .failure_description import FailureDescription, FailureDescriptionDict


class DatabaseSnapshotInfo(SdkBaseModel):
    id: str = Field(alias="Id")
    """The identifier of the current snapshot of the table in source database endpoint. Amazon Data Firehose is in
    preview release and is subject to change."""

    table: str = Field(alias="Table")
    """The fully qualified name of the table in source database endpoint that Firehose reads. Amazon Data Firehose is in
    preview release and is subject to change."""

    request_timestamp: RFC3339DateTime = Field(alias="RequestTimestamp")
    """The timestamp when the current snapshot is taken on the table. Amazon Data Firehose is in preview release and is
    subject to change."""

    requested_by: RequestedByOrStr = Field(alias="RequestedBy")
    """The principal that sent the request to take the current snapshot on the table. Amazon Data Firehose is in preview
    release and is subject to change."""

    status: StatusOrStr = Field(alias="Status")
    """The status of the current snapshot of the table. Amazon Data Firehose is in preview release and is subject to
    change."""

    failure_description: Optional[FailureDescription] = Field(default=UNSET, alias="FailureDescription")


class DatabaseSnapshotInfoDict(TypedDict):
    id: str
    table: str
    request_timestamp: RFC3339DateTime
    requested_by: RequestedByOrStr
    status: StatusOrStr
    failure_description: NotRequired[FailureDescriptionDict]
