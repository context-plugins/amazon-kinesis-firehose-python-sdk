from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .amazonopensearchservice_buffering_hints import (
    AmazonopensearchserviceBufferingHints,
    AmazonopensearchserviceBufferingHintsDict,
)
from .amazonopensearchservice_retry_options import (
    AmazonopensearchserviceRetryOptions,
    AmazonopensearchserviceRetryOptionsDict,
)
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .document_id_options import DocumentIdOptions, DocumentIdOptionsDict
from .enums.index_rotation_period_amazonopensearchservice_destination_update import (
    IndexRotationPeriodAmazonopensearchserviceDestinationUpdateOrStr,
)
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .s3_destination_update import S3DestinationUpdate, S3DestinationUpdateDict


class AmazonopensearchserviceDestinationUpdate(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The Amazon Resource Name (ARN) of the IAM role to be assumed by Firehose for calling the Amazon OpenSearch
    Service Configuration API and for indexing documents."""

    domain_arn: Optional[str] = Field(default=UNSET, alias="DomainARN")
    """The ARN of the Amazon OpenSearch Service domain. The IAM role must have permissions for DescribeDomain,
    DescribeDomains, and DescribeDomainConfig after assuming the IAM role specified in RoleARN."""

    cluster_endpoint: Optional[str] = Field(default=UNSET, alias="ClusterEndpoint")
    """The endpoint to use when communicating with the cluster. Specify either this ClusterEndpoint or the DomainARN
    field."""

    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """The Amazon OpenSearch Service index name."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The Amazon OpenSearch Service type name. For Elasticsearch 6.x, there can be only one type per index. If you try
    to specify a new type for an existing index that already has another type, Firehose returns an error during runtime.
    If you upgrade Elasticsearch from 6.x to 7.x and don’t update your Firehose stream, Firehose still delivers data to
    Elasticsearch with the old index name and type name. If you want to update your Firehose stream with a new index
    name, provide an empty string for TypeName."""

    index_rotation_period: Optional[IndexRotationPeriodAmazonopensearchserviceDestinationUpdateOrStr] = Field(
        default=UNSET, alias="IndexRotationPeriod"
    )
    """The Amazon OpenSearch Service index rotation period. Index rotation appends a timestamp to IndexName to
    facilitate the expiration of old data."""

    buffering_hints: Optional[AmazonopensearchserviceBufferingHints] = Field(default=UNSET, alias="BufferingHints")
    retry_options: Optional[AmazonopensearchserviceRetryOptions] = Field(default=UNSET, alias="RetryOptions")
    s3_update: Optional[S3DestinationUpdate] = Field(default=UNSET, alias="S3Update")
    processing_configuration: Optional[ProcessingConfiguration] = Field(default=UNSET, alias="ProcessingConfiguration")
    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )
    document_id_options: Optional[DocumentIdOptions] = Field(default=UNSET, alias="DocumentIdOptions")


class AmazonopensearchserviceDestinationUpdateDict(TypedDict):
    role_arn: NotRequired[str]
    domain_arn: NotRequired[str]
    cluster_endpoint: NotRequired[str]
    index_name: NotRequired[str]
    type_name: NotRequired[str]
    index_rotation_period: NotRequired[IndexRotationPeriodAmazonopensearchserviceDestinationUpdateOrStr]
    buffering_hints: NotRequired[AmazonopensearchserviceBufferingHintsDict]
    retry_options: NotRequired[AmazonopensearchserviceRetryOptionsDict]
    s3_update: NotRequired[S3DestinationUpdateDict]
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    document_id_options: NotRequired[DocumentIdOptionsDict]
