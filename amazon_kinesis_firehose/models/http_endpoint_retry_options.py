from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HttpEndpointRetryOptions(SdkBaseModel):
    duration_in_seconds: Optional[int] = Field(default=UNSET, alias="DurationInSeconds")
    """The total amount of time that Firehose spends on retries. This duration starts after the initial attempt to send
    data to the custom destination via HTTPS endpoint fails. It doesn't include the periods during which Firehose waits
    for acknowledgment from the specified destination after each attempt."""


class HttpEndpointRetryOptionsDict(TypedDict):
    duration_in_seconds: NotRequired[int]
