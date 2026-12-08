from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SnowflakeRetryOptions(SdkBaseModel):
    duration_in_seconds: Optional[int] = Field(default=UNSET, alias="DurationInSeconds")
    """the time period where Firehose will retry sending data to the chosen HTTP endpoint."""


class SnowflakeRetryOptionsDict(TypedDict):
    duration_in_seconds: NotRequired[int]
