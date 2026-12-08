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
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .s3_destination_update import S3DestinationUpdate, S3DestinationUpdateDict


class AmazonOpenSearchServerlessDestinationUpdate(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The Amazon Resource Name (ARN) of the IAM role to be assumed by Firehose for calling the Serverless offering for
    Amazon OpenSearch Service Configuration API and for indexing documents."""

    collection_endpoint: Optional[str] = Field(default=UNSET, alias="CollectionEndpoint")
    """The endpoint to use when communicating with the collection in the Serverless offering for Amazon OpenSearch
    Service."""

    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """The Serverless offering for Amazon OpenSearch Service index name."""

    buffering_hints: Optional[AmazonOpenSearchServerlessBufferingHints] = Field(default=UNSET, alias="BufferingHints")
    retry_options: Optional[AmazonOpenSearchServerlessRetryOptions] = Field(default=UNSET, alias="RetryOptions")
    s3_update: Optional[S3DestinationUpdate] = Field(default=UNSET, alias="S3Update")
    processing_configuration: Optional[ProcessingConfiguration] = Field(default=UNSET, alias="ProcessingConfiguration")
    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )


class AmazonOpenSearchServerlessDestinationUpdateDict(TypedDict):
    role_arn: NotRequired[str]
    collection_endpoint: NotRequired[str]
    index_name: NotRequired[str]
    buffering_hints: NotRequired[AmazonOpenSearchServerlessBufferingHintsDict]
    retry_options: NotRequired[AmazonOpenSearchServerlessRetryOptionsDict]
    s3_update: NotRequired[S3DestinationUpdateDict]
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
