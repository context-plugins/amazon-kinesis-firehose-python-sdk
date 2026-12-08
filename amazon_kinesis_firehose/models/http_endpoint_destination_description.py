from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .enums.s3_backup_mode_all_data import S3BackupModeAllDataOrStr
from .http_endpoint_buffering_hints import HttpEndpointBufferingHints, HttpEndpointBufferingHintsDict
from .http_endpoint_description import HttpEndpointDescription, HttpEndpointDescriptionDict
from .http_endpoint_request_configuration import HttpEndpointRequestConfiguration, HttpEndpointRequestConfigurationDict
from .http_endpoint_retry_options import HttpEndpointRetryOptions, HttpEndpointRetryOptionsDict
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .s3_destination_description import S3DestinationDescription, S3DestinationDescriptionDict
from .secrets_manager_configuration import SecretsManagerConfiguration, SecretsManagerConfigurationDict


class HttpEndpointDestinationDescription(SdkBaseModel):
    endpoint_configuration: Optional[HttpEndpointDescription] = Field(default=UNSET, alias="EndpointConfiguration")
    buffering_hints: Optional[HttpEndpointBufferingHints] = Field(default=UNSET, alias="BufferingHints")
    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )
    request_configuration: Optional[HttpEndpointRequestConfiguration] = Field(
        default=UNSET, alias="RequestConfiguration"
    )
    processing_configuration: Optional[ProcessingConfiguration] = Field(default=UNSET, alias="ProcessingConfiguration")
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """Firehose uses this IAM role for all the permissions that the delivery stream needs."""

    retry_options: Optional[HttpEndpointRetryOptions] = Field(default=UNSET, alias="RetryOptions")
    s3_backup_mode: Optional[S3BackupModeAllDataOrStr] = Field(default=UNSET, alias="S3BackupMode")
    """Describes the S3 bucket backup options for the data that Kinesis Firehose delivers to the HTTP endpoint
    destination. You can back up all documents (AllData) or only the documents that Firehose could not deliver to the
    specified HTTP endpoint destination (FailedDataOnly)."""

    s3_destination_description: Optional[S3DestinationDescription] = Field(
        default=UNSET, alias="S3DestinationDescription"
    )
    secrets_manager_configuration: Optional[SecretsManagerConfiguration] = Field(
        default=UNSET, alias="SecretsManagerConfiguration"
    )


class HttpEndpointDestinationDescriptionDict(TypedDict):
    endpoint_configuration: NotRequired[HttpEndpointDescriptionDict]
    buffering_hints: NotRequired[HttpEndpointBufferingHintsDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    request_configuration: NotRequired[HttpEndpointRequestConfigurationDict]
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    role_arn: NotRequired[str]
    retry_options: NotRequired[HttpEndpointRetryOptionsDict]
    s3_backup_mode: NotRequired[S3BackupModeAllDataOrStr]
    s3_destination_description: NotRequired[S3DestinationDescriptionDict]
    secrets_manager_configuration: NotRequired[SecretsManagerConfigurationDict]
