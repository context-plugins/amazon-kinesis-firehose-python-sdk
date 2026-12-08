from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .amazon_open_search_serverless_buffering_hints import (
    AmazonOpenSearchServerlessBufferingHints,
    AmazonOpenSearchServerlessBufferingHintsDict,
)
from .amazon_open_search_serverless_retry_options import (
    AmazonOpenSearchServerlessRetryOptions,
    AmazonOpenSearchServerlessRetryOptionsDict,
)
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .enums.s3_backup_mode_variant_bcjtcs import S3BackupModeVariantBcjtcsOrStr
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .s3_destination_description import S3DestinationDescription, S3DestinationDescriptionDict
from .vpc_configuration_description import VpcConfigurationDescription, VpcConfigurationDescriptionDict


class AmazonOpenSearchServerlessDestinationDescription(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The Amazon Resource Name (ARN) of the Amazon Web Services credentials."""

    collection_endpoint: Optional[str] = Field(default=UNSET, alias="CollectionEndpoint")
    """The endpoint to use when communicating with the collection in the Serverless offering for Amazon OpenSearch
    Service."""

    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """The Serverless offering for Amazon OpenSearch Service index name."""

    buffering_hints: Optional[AmazonOpenSearchServerlessBufferingHints] = Field(default=UNSET, alias="BufferingHints")
    retry_options: Optional[AmazonOpenSearchServerlessRetryOptions] = Field(default=UNSET, alias="RetryOptions")
    s3_backup_mode: Optional[S3BackupModeVariantBcjtcsOrStr] = Field(default=UNSET, alias="S3BackupMode")
    """The Amazon S3 backup mode."""

    s3_destination_description: Optional[S3DestinationDescription] = Field(
        default=UNSET, alias="S3DestinationDescription"
    )
    processing_configuration: Optional[ProcessingConfiguration] = Field(default=UNSET, alias="ProcessingConfiguration")
    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )
    vpc_configuration_description: Optional[VpcConfigurationDescription] = Field(
        default=UNSET, alias="VpcConfigurationDescription"
    )


class AmazonOpenSearchServerlessDestinationDescriptionDict(TypedDict):
    role_arn: NotRequired[str]
    collection_endpoint: NotRequired[str]
    index_name: NotRequired[str]
    buffering_hints: NotRequired[AmazonOpenSearchServerlessBufferingHintsDict]
    retry_options: NotRequired[AmazonOpenSearchServerlessRetryOptionsDict]
    s3_backup_mode: NotRequired[S3BackupModeVariantBcjtcsOrStr]
    s3_destination_description: NotRequired[S3DestinationDescriptionDict]
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    vpc_configuration_description: NotRequired[VpcConfigurationDescriptionDict]
