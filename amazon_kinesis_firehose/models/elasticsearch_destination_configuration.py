from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .document_id_options import DocumentIdOptions, DocumentIdOptionsDict
from .elasticsearch_buffering_hints import ElasticsearchBufferingHints, ElasticsearchBufferingHintsDict
from .elasticsearch_retry_options import ElasticsearchRetryOptions, ElasticsearchRetryOptionsDict
from .enums.index_rotation_period_elasticsearch_destination_configuration import (
    IndexRotationPeriodElasticsearchDestinationConfigurationOrStr,
)
from .enums.s3_backup_mode_elasticsearch_destination_configuration import (
    S3BackupModeElasticsearchDestinationConfigurationOrStr,
)
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .s3_destination_configuration import S3DestinationConfiguration, S3DestinationConfigurationDict
from .vpc_configuration import VpcConfiguration, VpcConfigurationDict


class ElasticsearchDestinationConfiguration(SdkBaseModel):
    role_arn: str = Field(alias="RoleARN")
    """The Amazon Resource Name (ARN) of the IAM role to be assumed by Firehose for calling the Amazon OpenSearch
    Service Configuration API and for indexing documents. For more information, see Grant Firehose Access to an Amazon
    S3 Destination and Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces."""

    domain_arn: Optional[str] = Field(default=UNSET, alias="DomainARN")
    """The ARN of the Amazon OpenSearch Service domain. The IAM role must have permissions for DescribeDomain,
    DescribeDomains, and DescribeDomainConfig after assuming the role specified in RoleARN. For more information, see
    Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces. Specify either ClusterEndpoint or
    DomainARN."""

    cluster_endpoint: Optional[str] = Field(default=UNSET, alias="ClusterEndpoint")
    """The endpoint to use when communicating with the cluster. Specify either this ClusterEndpoint or the DomainARN
    field."""

    index_name: str = Field(alias="IndexName")
    """The Elasticsearch index name."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The Elasticsearch type name. For Elasticsearch 6.x, there can be only one type per index. If you try to specify a
    new type for an existing index that already has another type, Firehose returns an error during run time. For
    Elasticsearch 7.x, don't specify a TypeName."""

    index_rotation_period: Optional[IndexRotationPeriodElasticsearchDestinationConfigurationOrStr] = Field(
        default=UNSET, alias="IndexRotationPeriod"
    )
    """The Elasticsearch index rotation period. Index rotation appends a timestamp to the IndexName to facilitate the
    expiration of old data. For more information, see Index Rotation for the Amazon OpenSearch Service Destination. The
    default value is OneDay."""

    buffering_hints: Optional[ElasticsearchBufferingHints] = Field(default=UNSET, alias="BufferingHints")
    retry_options: Optional[ElasticsearchRetryOptions] = Field(default=UNSET, alias="RetryOptions")
    s3_backup_mode: Optional[S3BackupModeElasticsearchDestinationConfigurationOrStr] = Field(
        default=UNSET, alias="S3BackupMode"
    )
    """Defines how documents should be delivered to Amazon S3. When it is set to FailedDocumentsOnly, Firehose writes
    any documents that could not be indexed to the configured Amazon S3 destination, with
    AmazonOpenSearchService-failed/ appended to the key prefix. When set to AllDocuments, Firehose delivers all incoming
    records to Amazon S3, and also writes failed documents with AmazonOpenSearchService-failed/ appended to the prefix.
    For more information, see Amazon S3 Backup for the Amazon OpenSearch Service Destination. Default value is
    FailedDocumentsOnly. You can't change this backup mode after yo"""

    s3_configuration: S3DestinationConfiguration = Field(alias="S3Configuration")
    processing_configuration: Optional[ProcessingConfiguration] = Field(default=UNSET, alias="ProcessingConfiguration")
    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )
    vpc_configuration: Optional[VpcConfiguration] = Field(default=UNSET, alias="VpcConfiguration")
    document_id_options: Optional[DocumentIdOptions] = Field(default=UNSET, alias="DocumentIdOptions")


class ElasticsearchDestinationConfigurationDict(TypedDict):
    role_arn: str
    domain_arn: NotRequired[str]
    cluster_endpoint: NotRequired[str]
    index_name: str
    type_name: NotRequired[str]
    index_rotation_period: NotRequired[IndexRotationPeriodElasticsearchDestinationConfigurationOrStr]
    buffering_hints: NotRequired[ElasticsearchBufferingHintsDict]
    retry_options: NotRequired[ElasticsearchRetryOptionsDict]
    s3_backup_mode: NotRequired[S3BackupModeElasticsearchDestinationConfigurationOrStr]
    s3_configuration: S3DestinationConfigurationDict
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    vpc_configuration: NotRequired[VpcConfigurationDict]
    document_id_options: NotRequired[DocumentIdOptionsDict]
