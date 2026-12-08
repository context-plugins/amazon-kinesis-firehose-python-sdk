from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetryOptionsModel(SdkBaseModel):
    duration_in_seconds: Optional[int] = Field(default=UNSET, alias="DurationInSeconds")
    """The period of time during which Firehose retries to deliver data to the specified destination."""


class RetryOptionsModelDict(TypedDict):
    duration_in_seconds: NotRequired[int]
