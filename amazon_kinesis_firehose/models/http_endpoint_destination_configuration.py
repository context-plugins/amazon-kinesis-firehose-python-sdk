from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .enums.s3_backup_mode_http_endpoint_destination_configuration import (
    S3BackupModeHttpEndpointDestinationConfigurationOrStr,
)
from .http_endpoint_buffering_hints import HttpEndpointBufferingHints, HttpEndpointBufferingHintsDict
from .http_endpoint_configuration import HttpEndpointConfiguration, HttpEndpointConfigurationDict
from .http_endpoint_request_configuration import HttpEndpointRequestConfiguration, HttpEndpointRequestConfigurationDict
from .http_endpoint_retry_options import HttpEndpointRetryOptions, HttpEndpointRetryOptionsDict
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .s3_destination_configuration import S3DestinationConfiguration, S3DestinationConfigurationDict
from .secrets_manager_configuration import SecretsManagerConfiguration, SecretsManagerConfigurationDict


class HttpEndpointDestinationConfiguration(SdkBaseModel):
    endpoint_configuration: HttpEndpointConfiguration = Field(alias="EndpointConfiguration")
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
    s3_backup_mode: Optional[S3BackupModeHttpEndpointDestinationConfigurationOrStr] = Field(
        default=UNSET, alias="S3BackupMode"
    )
    """Describes the S3 bucket backup options for the data that Firehose delivers to the HTTP endpoint destination. You
    can back up all documents (AllData) or only the documents that Firehose could not deliver to the specified HTTP
    endpoint destination (FailedDataOnly)."""

    s3_configuration: S3DestinationConfiguration = Field(alias="S3Configuration")
    secrets_manager_configuration: Optional[SecretsManagerConfiguration] = Field(
        default=UNSET, alias="SecretsManagerConfiguration"
    )


class HttpEndpointDestinationConfigurationDict(TypedDict):
    endpoint_configuration: HttpEndpointConfigurationDict
    buffering_hints: NotRequired[HttpEndpointBufferingHintsDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    request_configuration: NotRequired[HttpEndpointRequestConfigurationDict]
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    role_arn: NotRequired[str]
    retry_options: NotRequired[HttpEndpointRetryOptionsDict]
    s3_backup_mode: NotRequired[S3BackupModeHttpEndpointDestinationConfigurationOrStr]
    s3_configuration: S3DestinationConfigurationDict
    secrets_manager_configuration: NotRequired[SecretsManagerConfigurationDict]
