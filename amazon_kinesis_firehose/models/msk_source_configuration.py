from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .authentication_configuration import AuthenticationConfiguration, AuthenticationConfigurationDict


class MskSourceConfiguration(SdkBaseModel):
    msk_cluster_arn: str = Field(alias="MSKClusterARN")
    """The ARN of the Amazon MSK cluster."""

    topic_name: str = Field(alias="TopicName")
    """The topic name within the Amazon MSK cluster."""

    authentication_configuration: AuthenticationConfiguration = Field(alias="AuthenticationConfiguration")
    read_from_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReadFromTimestamp")
    """The start date and time in UTC for the offset position within your MSK topic from where Firehose begins to read.
    By default, this is set to timestamp when Firehose becomes Active. If you want to create a Firehose stream with
    Earliest start position from SDK or CLI, you need to set the ReadFromTimestamp parameter to Epoch
    (1970-01-01T00:00:00Z)."""


class MskSourceConfigurationDict(TypedDict):
    msk_cluster_arn: str
    topic_name: str
    authentication_configuration: AuthenticationConfigurationDict
    read_from_timestamp: NotRequired[RFC3339DateTime]
