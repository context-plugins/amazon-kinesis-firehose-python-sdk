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
from .enums.index_rotation_period_amazonopensearchservice_destination_description import (
    IndexRotationPeriodAmazonopensearchserviceDestinationDescriptionOrStr,
)
from .enums.s3_backup_mode_variant_bcjtcs import S3BackupModeVariantBcjtcsOrStr
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .s3_destination_description import S3DestinationDescription, S3DestinationDescriptionDict
from .vpc_configuration_description import VpcConfigurationDescription, VpcConfigurationDescriptionDict


class AmazonopensearchserviceDestinationDescription(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The Amazon Resource Name (ARN) of the Amazon Web Services credentials."""

    domain_arn: Optional[str] = Field(default=UNSET, alias="DomainARN")
    """The ARN of the Amazon OpenSearch Service domain."""

    cluster_endpoint: Optional[str] = Field(default=UNSET, alias="ClusterEndpoint")
    """The endpoint to use when communicating with the cluster. Firehose uses either this ClusterEndpoint or the
    DomainARN field to send data to Amazon OpenSearch Service."""

    index_name: Optional[str] = Field(default=UNSET, alias="IndexName")
    """The Amazon OpenSearch Service index name."""

    type_name: Optional[str] = Field(default=UNSET, alias="TypeName")
    """The Amazon OpenSearch Service type name. This applies to Elasticsearch 6.x and lower versions. For Elasticsearch
    7.x and OpenSearch Service 1.x, there's no value for TypeName."""

    index_rotation_period: Optional[IndexRotationPeriodAmazonopensearchserviceDestinationDescriptionOrStr] = Field(
        default=UNSET, alias="IndexRotationPeriod"
    )
    """The Amazon OpenSearch Service index rotation period"""

    buffering_hints: Optional[AmazonopensearchserviceBufferingHints] = Field(default=UNSET, alias="BufferingHints")
    retry_options: Optional[AmazonopensearchserviceRetryOptions] = Field(default=UNSET, alias="RetryOptions")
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


class AmazonopensearchserviceDestinationDescriptionDict(TypedDict):
    role_arn: NotRequired[str]
    domain_arn: NotRequired[str]
    cluster_endpoint: NotRequired[str]
    index_name: NotRequired[str]
    type_name: NotRequired[str]
    index_rotation_period: NotRequired[IndexRotationPeriodAmazonopensearchserviceDestinationDescriptionOrStr]
    buffering_hints: NotRequired[AmazonopensearchserviceBufferingHintsDict]
    retry_options: NotRequired[AmazonopensearchserviceRetryOptionsDict]
    s3_backup_mode: NotRequired[S3BackupModeVariantBcjtcsOrStr]
    s3_destination_description: NotRequired[S3DestinationDescriptionDict]
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    vpc_configuration_description: NotRequired[VpcConfigurationDescriptionDict]
    document_id_options: NotRequired[DocumentIdOptionsDict]
