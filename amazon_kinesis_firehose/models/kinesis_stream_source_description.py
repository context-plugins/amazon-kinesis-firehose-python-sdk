from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class KinesisStreamSourceDescription(SdkBaseModel):
    kinesis_stream_arn: Optional[str] = Field(default=UNSET, alias="KinesisStreamARN")
    """The Amazon Resource Name (ARN) of the source Kinesis data stream. For more information, see Amazon Kinesis Data
    Streams ARN Format."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The ARN of the role used by the source Kinesis data stream. For more information, see Amazon Web Services
    Identity and Access Management (IAM) ARN Format."""

    delivery_start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeliveryStartTimestamp")
    """Firehose starts retrieving records from the Kinesis data stream starting with this timestamp."""


class KinesisStreamSourceDescriptionDict(TypedDict):
    kinesis_stream_arn: NotRequired[str]
    role_arn: NotRequired[str]
    delivery_start_timestamp: NotRequired[RFC3339DateTime]
