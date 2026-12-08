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
from .enums.s3_backup_mode import S3BackupModeOrStr
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .s3_destination_configuration import S3DestinationConfiguration, S3DestinationConfigurationDict
from .vpc_configuration import VpcConfiguration, VpcConfigurationDict


class AmazonOpenSearchServerlessDestinationConfiguration(SdkBaseModel):
    role_arn: str = Field(alias="RoleARN")
    """The Amazon Resource Name (ARN) of the IAM role to be assumed by Firehose for calling the Serverless offering for
    Amazon OpenSearch Service Configuration API and for indexing documents."""

    collection_endpoint: Optional[str] = Field(default=UNSET, alias="CollectionEndpoint")
    """The endpoint to use when communicating with the collection in the Serverless offering for Amazon OpenSearch
    Service."""

    index_name: str = Field(alias="IndexName")
    """The Serverless offering for Amazon OpenSearch Service index name."""

    buffering_hints: Optional[AmazonOpenSearchServerlessBufferingHints] = Field(default=UNSET, alias="BufferingHints")
    retry_options: Optional[AmazonOpenSearchServerlessRetryOptions] = Field(default=UNSET, alias="RetryOptions")
    s3_backup_mode: Optional[S3BackupModeOrStr] = Field(default=UNSET, alias="S3BackupMode")
    """Defines how documents should be delivered to Amazon S3. When it is set to FailedDocumentsOnly, Firehose writes
    any documents that could not be indexed to the configured Amazon S3 destination, with
    AmazonOpenSearchService-failed/ appended to the key prefix. When set to AllDocuments, Firehose delivers all incoming
    records to Amazon S3, and also writes failed documents with AmazonOpenSearchService-failed/ appended to the
    prefix."""

    s3_configuration: S3DestinationConfiguration = Field(alias="S3Configuration")
    processing_configuration: Optional[ProcessingConfiguration] = Field(default=UNSET, alias="ProcessingConfiguration")
    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )
    vpc_configuration: Optional[VpcConfiguration] = Field(default=UNSET, alias="VpcConfiguration")


class AmazonOpenSearchServerlessDestinationConfigurationDict(TypedDict):
    role_arn: str
    collection_endpoint: NotRequired[str]
    index_name: str
    buffering_hints: NotRequired[AmazonOpenSearchServerlessBufferingHintsDict]
    retry_options: NotRequired[AmazonOpenSearchServerlessRetryOptionsDict]
    s3_backup_mode: NotRequired[S3BackupModeOrStr]
    s3_configuration: S3DestinationConfigurationDict
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    vpc_configuration: NotRequired[VpcConfigurationDict]
