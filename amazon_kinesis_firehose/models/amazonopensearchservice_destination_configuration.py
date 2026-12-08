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
from .enums.index_rotation_period import IndexRotationPeriodOrStr
from .enums.s3_backup_mode import S3BackupModeOrStr
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .s3_destination_configuration import S3DestinationConfiguration, S3DestinationConfigurationDict
from .vpc_configuration import VpcConfiguration, VpcConfigurationDict


class AmazonopensearchserviceDestinationConfiguration(SdkBaseModel):
    role_arn: str = Field(alias="RoleARN")
    """The Amazon Resource Name (ARN) of the IAM role to be assumed by Firehose for calling the Amazon OpenSearch
    Service Configuration API and for indexing documents."""

    domain_arn: Optional[str] = Field(default=UNSET, alias="DomainARN")
    """The ARN of the Amazon OpenSearch Service domain. The IAM role must have permissions for
    DescribeElasticsearchDomain, DescribeElasticsearchDomains, and DescribeElasticsearchDomainConfig after assuming the
    role specified in RoleARN."""

    cluster_endpoint: Optional[str] = Field(default=UNSET, alias="ClusterEndpoint")
    """The endpoint to use when communicating with the cluster. Specify either this ClusterEndpoint or the DomainARN
    field."""

    index_name: str = Field(alias="IndexName")
    """The ElasticsearAmazon OpenSearch Service index name."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The Amazon OpenSearch Service type name. For Elasticsearch 6.x, there can be only one type per index. If you try
    to specify a new type for an existing index that already has another type, Firehose returns an error during run
    time."""

    index_rotation_period: Optional[IndexRotationPeriodOrStr] = Field(default=UNSET, alias="IndexRotationPeriod")
    """The Amazon OpenSearch Service index rotation period. Index rotation appends a timestamp to the IndexName to
    facilitate the expiration of old data."""

    buffering_hints: Optional[AmazonopensearchserviceBufferingHints] = Field(default=UNSET, alias="BufferingHints")
    retry_options: Optional[AmazonopensearchserviceRetryOptions] = Field(default=UNSET, alias="RetryOptions")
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
    document_id_options: Optional[DocumentIdOptions] = Field(default=UNSET, alias="DocumentIdOptions")


class AmazonopensearchserviceDestinationConfigurationDict(TypedDict):
    role_arn: str
    domain_arn: NotRequired[str]
    cluster_endpoint: NotRequired[str]
    index_name: str
    type_name: NotRequired[str]
    index_rotation_period: NotRequired[IndexRotationPeriodOrStr]
    buffering_hints: NotRequired[AmazonopensearchserviceBufferingHintsDict]
    retry_options: NotRequired[AmazonopensearchserviceRetryOptionsDict]
    s3_backup_mode: NotRequired[S3BackupModeOrStr]
    s3_configuration: S3DestinationConfigurationDict
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    vpc_configuration: NotRequired[VpcConfigurationDict]
    document_id_options: NotRequired[DocumentIdOptionsDict]
