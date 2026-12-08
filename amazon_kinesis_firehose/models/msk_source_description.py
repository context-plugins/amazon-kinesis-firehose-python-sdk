from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .authentication_configuration import AuthenticationConfiguration, AuthenticationConfigurationDict


class MskSourceDescription(SdkBaseModel):
    msk_cluster_arn: Optional[str] = Field(default=UNSET, alias="MSKClusterARN")
    """The ARN of the Amazon MSK cluster."""

    topic_name: Optional[str] = Field(default=UNSET, alias="TopicName")
    """The topic name within the Amazon MSK cluster."""

    authentication_configuration: Optional[AuthenticationConfiguration] = Field(
        default=UNSET, alias="AuthenticationConfiguration"
    )
    delivery_start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeliveryStartTimestamp")
    """Firehose starts retrieving records from the topic within the Amazon MSK cluster starting with this timestamp."""

    read_from_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReadFromTimestamp")
    """The start date and time in UTC for the offset position within your MSK topic from where Firehose begins to read.
    By default, this is set to timestamp when Firehose becomes Active. If you want to create a Firehose stream with
    Earliest start position from SDK or CLI, you need to set the ReadFromTimestampUTC parameter to Epoch
    (1970-01-01T00:00:00Z)."""


class MskSourceDescriptionDict(TypedDict):
    msk_cluster_arn: NotRequired[str]
    topic_name: NotRequired[str]
    authentication_configuration: NotRequired[AuthenticationConfigurationDict]
    delivery_start_timestamp: NotRequired[RFC3339DateTime]
    read_from_timestamp: NotRequired[RFC3339DateTime]
