from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SplunkRetryOptions(SdkBaseModel):
    duration_in_seconds: Optional[int] = Field(default=UNSET, alias="DurationInSeconds")
    """The total amount of time that Firehose spends on retries. This duration starts after the initial attempt to send
    data to Splunk fails. It doesn't include the periods during which Firehose waits for acknowledgment from Splunk
    after each attempt."""


class SplunkRetryOptionsDict(TypedDict):
    duration_in_seconds: NotRequired[int]
