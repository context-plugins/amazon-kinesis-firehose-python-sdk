from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .delivery_stream_encryption_configuration import (
    DeliveryStreamEncryptionConfiguration,
    DeliveryStreamEncryptionConfigurationDict,
)
from .destination_description import DestinationDescription, DestinationDescriptionDict
from .enums.delivery_stream_status import DeliveryStreamStatusOrStr
from .enums.delivery_stream_type_delivery_stream_description import DeliveryStreamTypeDeliveryStreamDescriptionOrStr
from .failure_description import FailureDescription, FailureDescriptionDict
from .source_description import SourceDescription, SourceDescriptionDict


class DeliveryStreamDescription(SdkBaseModel):
    delivery_stream_name: str = Field(alias="DeliveryStreamName")
    """The name of the Firehose stream."""

    delivery_stream_arn: str = Field(alias="DeliveryStreamARN")
    """The Amazon Resource Name (ARN) of the Firehose stream. For more information, see Amazon Resource Names (ARNs) and
    Amazon Web Services Service Namespaces."""

    delivery_stream_status: DeliveryStreamStatusOrStr = Field(alias="DeliveryStreamStatus")
    """The status of the Firehose stream. If the status of a Firehose stream is CREATING_FAILED, this status doesn't
    change, and you can't invoke CreateDeliveryStream again on it. However, you can invoke the DeleteDeliveryStream
    operation to delete it."""

    failure_description: Optional[FailureDescription] = Field(default=UNSET, alias="FailureDescription")
    delivery_stream_encryption_configuration: Optional[DeliveryStreamEncryptionConfiguration] = Field(
        default=UNSET, alias="DeliveryStreamEncryptionConfiguration"
    )
    delivery_stream_type: DeliveryStreamTypeDeliveryStreamDescriptionOrStr = Field(alias="DeliveryStreamType")
    """The Firehose stream type. This can be one of the following values: DirectPut: Provider applications access the
    Firehose stream directly. KinesisStreamAsSource: The Firehose stream uses a Kinesis data stream as a source."""

    version_id: str = Field(alias="VersionId")
    """Each time the destination is updated for a Firehose stream, the version ID is changed, and the current version ID
    is required when updating the destination. This is so that the service knows it is applying the changes to the
    correct version of the delivery stream."""

    create_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTimestamp")
    """The date and time that the Firehose stream was created."""

    last_update_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTimestamp")
    """The date and time that the Firehose stream was last updated."""

    source: Optional[SourceDescription] = Field(default=UNSET, alias="Source")
    destinations: list[DestinationDescription] = Field(alias="Destinations")
    """The destinations."""

    has_more_destinations: bool = Field(alias="HasMoreDestinations")
    """Indicates whether there are more destinations available to list."""


class DeliveryStreamDescriptionDict(TypedDict):
    delivery_stream_name: str
    delivery_stream_arn: str
    delivery_stream_status: DeliveryStreamStatusOrStr
    failure_description: NotRequired[FailureDescriptionDict]
    delivery_stream_encryption_configuration: NotRequired[DeliveryStreamEncryptionConfigurationDict]
    delivery_stream_type: DeliveryStreamTypeDeliveryStreamDescriptionOrStr
    version_id: str
    create_timestamp: NotRequired[RFC3339DateTime]
    last_update_timestamp: NotRequired[RFC3339DateTime]
    source: NotRequired[SourceDescriptionDict]
    destinations: list[DestinationDescriptionDict]
    has_more_destinations: bool
