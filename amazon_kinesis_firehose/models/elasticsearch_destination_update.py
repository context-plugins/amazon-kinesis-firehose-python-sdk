from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .document_id_options import DocumentIdOptions, DocumentIdOptionsDict
from .elasticsearch_buffering_hints import ElasticsearchBufferingHints, ElasticsearchBufferingHintsDict
from .elasticsearch_retry_options import ElasticsearchRetryOptions, ElasticsearchRetryOptionsDict
from .enums.index_rotation_period_elasticsearch_destination_update import (
    IndexRotationPeriodElasticsearchDestinationUpdateOrStr,
)
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .s3_destination_update import S3DestinationUpdate, S3DestinationUpdateDict


class ElasticsearchDestinationUpdate(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The Amazon Resource Name (ARN) of the IAM role to be assumed by Firehose for calling the Amazon OpenSearch
    Service Configuration API and for indexing documents. For more information, see Grant Firehose Access to an Amazon
    S3 Destination and Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces."""

    domain_arn: Optional[str] = Field(default=UNSET, alias="DomainARN")
    """The ARN of the Amazon OpenSearch Service domain. The IAM role must have permissions for DescribeDomain,
    DescribeDomains, and DescribeDomainConfig after assuming the IAM role specified in RoleARN. For more information,
    see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces. Specify either ClusterEndpoint or
    DomainARN."""

    cluster_endpoint: Optional[str] = Field(default=UNSET, alias="ClusterEndpoint")
    """The endpoint to use when communicating with the cluster. Specify either this ClusterEndpoint or the DomainARN
    field."""

    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """The Elasticsearch index name."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The Elasticsearch type name. For Elasticsearch 6.x, there can be only one type per index. If you try to specify a
    new type for an existing index that already has another type, Firehose returns an error during runtime. If you
    upgrade Elasticsearch from 6.x to 7.x and don’t update your Firehose stream, Firehose still delivers data to
    Elasticsearch with the old index name and type name. If you want to update your Firehose stream with a new index
    name, provide an empty string for TypeName."""

    index_rotation_period: Optional[IndexRotationPeriodElasticsearchDestinationUpdateOrStr] = Field(
        default=UNSET, alias="IndexRotationPeriod"
    )
    """The Elasticsearch index rotation period. Index rotation appends a timestamp to IndexName to facilitate the
    expiration of old data. For more information, see Index Rotation for the Amazon OpenSearch Service Destination.
    Default value is OneDay."""

    buffering_hints: Optional[ElasticsearchBufferingHints] = Field(default=UNSET, alias="BufferingHints")
    retry_options: Optional[ElasticsearchRetryOptions] = Field(default=UNSET, alias="RetryOptions")
    s3_update: Optional[S3DestinationUpdate] = Field(default=UNSET, alias="S3Update")
    processing_configuration: Optional[ProcessingConfiguration] = Field(default=UNSET, alias="ProcessingConfiguration")
    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )
    document_id_options: Optional[DocumentIdOptions] = Field(default=UNSET, alias="DocumentIdOptions")


class ElasticsearchDestinationUpdateDict(TypedDict):
    role_arn: NotRequired[str]
    domain_arn: NotRequired[str]
    cluster_endpoint: NotRequired[str]
    index_name: NotRequired[str]
    type_name: NotRequired[str]
    index_rotation_period: NotRequired[IndexRotationPeriodElasticsearchDestinationUpdateOrStr]
    buffering_hints: NotRequired[ElasticsearchBufferingHintsDict]
    retry_options: NotRequired[ElasticsearchRetryOptionsDict]
    s3_update: NotRequired[S3DestinationUpdateDict]
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    document_id_options: NotRequired[DocumentIdOptionsDict]
