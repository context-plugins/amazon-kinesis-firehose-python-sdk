from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RedshiftRetryOptions(SdkBaseModel):
    duration_in_seconds: Optional[int] = Field(default=UNSET, alias="DurationInSeconds")
    """The length of time during which Firehose retries delivery after a failure, starting from the initial request and
    including the first attempt. The default value is 3600 seconds (60 minutes). Firehose does not retry if the value of
    DurationInSeconds is 0 (zero) or if the first delivery attempt takes longer than the current value."""


class RedshiftRetryOptionsDict(TypedDict):
    duration_in_seconds: NotRequired[int]
