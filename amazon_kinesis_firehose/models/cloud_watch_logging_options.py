from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudWatchLoggingOptions(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Enables or disables CloudWatch logging."""

    log_group_name: Optional[str] = Field(default=UNSET, alias="LogGroupName")
    """The CloudWatch group name for logging. This value is required if CloudWatch logging is enabled."""

    log_stream_name: Optional[str] = Field(default=UNSET, alias="LogStreamName")
    """The CloudWatch log stream name for logging. This value is required if CloudWatch logging is enabled."""


class CloudWatchLoggingOptionsDict(TypedDict):
    enabled: NotRequired[bool]
    log_group_name: NotRequired[str]
    log_stream_name: NotRequired[str]
