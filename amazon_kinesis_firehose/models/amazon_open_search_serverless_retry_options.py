from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AmazonOpenSearchServerlessRetryOptions(SdkBaseModel):
    duration_in_seconds: Optional[int] = Field(default=UNSET, alias="DurationInSeconds")
    """After an initial failure to deliver to the Serverless offering for Amazon OpenSearch Service, the total amount of
    time during which Firehose retries delivery (including the first attempt). After this time has elapsed, the failed
    documents are written to Amazon S3. Default value is 300 seconds (5 minutes). A value of 0 (zero) results in no
    retries."""


class AmazonOpenSearchServerlessRetryOptionsDict(TypedDict):
    duration_in_seconds: NotRequired[int]
