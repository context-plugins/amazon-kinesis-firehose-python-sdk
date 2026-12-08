from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KinesisStreamSourceConfiguration(SdkBaseModel):
    kinesis_stream_arn: str = Field(alias="KinesisStreamARN")
    """The ARN of the source Kinesis data stream. For more information, see Amazon Kinesis Data Streams ARN Format."""

    role_arn: str = Field(alias="RoleARN")
    """The ARN of the role that provides access to the source Kinesis data stream. For more information, see Amazon Web
    Services Identity and Access Management (IAM) ARN Format."""


class KinesisStreamSourceConfigurationDict(TypedDict):
    kinesis_stream_arn: str
    role_arn: str
