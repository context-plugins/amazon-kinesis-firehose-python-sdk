from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .enums.hec_endpoint_type import HecEndpointTypeOrStr
from .enums.s3_backup_mode_splunk_destination_description import S3BackupModeSplunkDestinationDescriptionOrStr
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .s3_destination_description import S3DestinationDescription, S3DestinationDescriptionDict
from .secrets_manager_configuration import SecretsManagerConfiguration, SecretsManagerConfigurationDict
from .splunk_buffering_hints import SplunkBufferingHints, SplunkBufferingHintsDict
from .splunk_retry_options import SplunkRetryOptions, SplunkRetryOptionsDict


class SplunkDestinationDescription(SdkBaseModel):
    hec_endpoint: Optional[str] = Field(default=UNSET, alias="HECEndpoint")
    """The HTTP Event Collector (HEC) endpoint to which Firehose sends your data."""

    hec_endpoint_type: Optional[HecEndpointTypeOrStr] = Field(default=UNSET, alias="HECEndpointType")
    """This type can be either "Raw" or "Event."
    """

    hec_token: Optional[str] = Field(default=UNSET, alias="HECToken")
    """A GUID you obtain from your Splunk cluster when you create a new HEC endpoint."""

    hec_acknowledgment_timeout_in_seconds: Optional[int] = Field(
        default=UNSET, alias="HECAcknowledgmentTimeoutInSeconds"
    )
    """The amount of time that Firehose waits to receive an acknowledgment from Splunk after it sends it data. At the
    end of the timeout period, Firehose either tries to send the data again or considers it an error, based on your
    retry settings."""

    retry_options: Optional[SplunkRetryOptions] = Field(default=UNSET, alias="RetryOptions")
    s3_backup_mode: Optional[S3BackupModeSplunkDestinationDescriptionOrStr] = Field(default=UNSET, alias="S3BackupMode")
    """Defines how documents should be delivered to Amazon S3. When set to FailedDocumentsOnly, Firehose writes any data
    that could not be indexed to the configured Amazon S3 destination. When set to AllDocuments, Firehose delivers all
    incoming records to Amazon S3, and also writes failed documents to Amazon S3. Default value is
    FailedDocumentsOnly."""

    s3_destination_description: Optional[S3DestinationDescription] = Field(
        default=UNSET, alias="S3DestinationDescription"
    )
    processing_configuration: Optional[ProcessingConfiguration] = Field(default=UNSET, alias="ProcessingConfiguration")
    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )
    buffering_hints: Optional[SplunkBufferingHints] = Field(default=UNSET, alias="BufferingHints")
    secrets_manager_configuration: Optional[SecretsManagerConfiguration] = Field(
        default=UNSET, alias="SecretsManagerConfiguration"
    )


class SplunkDestinationDescriptionDict(TypedDict):
    hec_endpoint: NotRequired[str]
    hec_endpoint_type: NotRequired[HecEndpointTypeOrStr]
    hec_token: NotRequired[str]
    hec_acknowledgment_timeout_in_seconds: NotRequired[int]
    retry_options: NotRequired[SplunkRetryOptionsDict]
    s3_backup_mode: NotRequired[S3BackupModeSplunkDestinationDescriptionOrStr]
    s3_destination_description: NotRequired[S3DestinationDescriptionDict]
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    buffering_hints: NotRequired[SplunkBufferingHintsDict]
    secrets_manager_configuration: NotRequired[SecretsManagerConfigurationDict]
