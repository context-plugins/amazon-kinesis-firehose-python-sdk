from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .document_id_options import DocumentIdOptions, DocumentIdOptionsDict
from .elasticsearch_buffering_hints import ElasticsearchBufferingHints, ElasticsearchBufferingHintsDict
from .elasticsearch_retry_options import ElasticsearchRetryOptions, ElasticsearchRetryOptionsDict
from .enums.index_rotation_period_elasticsearch_destination_description import (
    IndexRotationPeriodElasticsearchDestinationDescriptionOrStr,
)
from .enums.s3_backup_mode_variant_bcjtcs import S3BackupModeVariantBcjtcsOrStr
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .s3_destination_description import S3DestinationDescription, S3DestinationDescriptionDict
from .vpc_configuration_description import VpcConfigurationDescription, VpcConfigurationDescriptionDict


class ElasticsearchDestinationDescription(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The Amazon Resource Name (ARN) of the Amazon Web Services credentials. For more information, see Amazon Resource
    Names (ARNs) and Amazon Web Services Service Namespaces."""

    domain_arn: Optional[str] = Field(default=UNSET, alias="DomainARN")
    """The ARN of the Amazon OpenSearch Service domain. For more information, see Amazon Resource Names (ARNs) and
    Amazon Web Services Service Namespaces. Firehose uses either ClusterEndpoint or DomainARN to send data to Amazon
    OpenSearch Service."""

    cluster_endpoint: Optional[str] = Field(default=UNSET, alias="ClusterEndpoint")
    """The endpoint to use when communicating with the cluster. Firehose uses either this ClusterEndpoint or the
    DomainARN field to send data to Amazon OpenSearch Service."""

    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """The Elasticsearch index name."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The Elasticsearch type name. This applies to Elasticsearch 6.x and lower versions. For Elasticsearch 7.x and
    OpenSearch Service 1.x, there's no value for TypeName."""

    index_rotation_period: Optional[IndexRotationPeriodElasticsearchDestinationDescriptionOrStr] = Field(
        default=UNSET, alias="IndexRotationPeriod"
    )
    """The Elasticsearch index rotation period"""

    buffering_hints: Optional[ElasticsearchBufferingHints] = Field(default=UNSET, alias="BufferingHints")
    retry_options: Optional[ElasticsearchRetryOptions] = Field(default=UNSET, alias="RetryOptions")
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
    document_id_options: Optional[DocumentIdOptions] = Field(default=UNSET, alias="DocumentIdOptions")


class ElasticsearchDestinationDescriptionDict(TypedDict):
    role_arn: NotRequired[str]
    domain_arn: NotRequired[str]
    cluster_endpoint: NotRequired[str]
    index_name: NotRequired[str]
    type_name: NotRequired[str]
    index_rotation_period: NotRequired[IndexRotationPeriodElasticsearchDestinationDescriptionOrStr]
    buffering_hints: NotRequired[ElasticsearchBufferingHintsDict]
    retry_options: NotRequired[ElasticsearchRetryOptionsDict]
    s3_backup_mode: NotRequired[S3BackupModeVariantBcjtcsOrStr]
    s3_destination_description: NotRequired[S3DestinationDescriptionDict]
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    vpc_configuration_description: NotRequired[VpcConfigurationDescriptionDict]
    document_id_options: NotRequired[DocumentIdOptionsDict]
