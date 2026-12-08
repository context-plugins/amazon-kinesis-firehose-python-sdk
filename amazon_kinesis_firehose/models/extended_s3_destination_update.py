from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .buffering_hints import BufferingHints, BufferingHintsDict
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .data_format_conversion_configuration import (
    DataFormatConversionConfiguration,
    DataFormatConversionConfigurationDict,
)
from .dynamic_partitioning_configuration import DynamicPartitioningConfiguration, DynamicPartitioningConfigurationDict
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .enums.compression_format_variant_zivqhv import CompressionFormatVariantZivqhvOrStr
from .enums.s3_backup_mode_without_all_documents import S3BackupModeWithoutAllDocumentsOrStr
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .s3_destination_update import S3DestinationUpdate, S3DestinationUpdateDict


class ExtendedS3DestinationUpdate(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The Amazon Resource Name (ARN) of the Amazon Web Services credentials. For more information, see Amazon Resource
    Names (ARNs) and Amazon Web Services Service Namespaces."""

    bucket_arn: Optional[str] = Field(default=UNSET, alias="BucketARN")
    """The ARN of the S3 bucket. For more information, see Amazon Resource Names (ARNs) and Amazon Web Services Service
    Namespaces."""

    prefix: Optional[str] = Field(default=UNSET, alias="Prefix")
    """The "YYYY/MM/DD/HH" time format prefix is automatically used for delivered Amazon S3 files. You can also specify
    a custom prefix, as described in Custom Prefixes for Amazon S3 Objects."""

    error_output_prefix: Optional[str] = Field(default=UNSET, alias="ErrorOutputPrefix")
    """A prefix that Firehose evaluates and adds to failed records before writing them to S3. This prefix appears
    immediately following the bucket name. For information about how to specify this prefix, see Custom Prefixes for
    Amazon S3 Objects."""

    buffering_hints: Optional[BufferingHints] = Field(default=UNSET, alias="BufferingHints")
    compression_format: Optional[CompressionFormatVariantZivqhvOrStr] = Field(default=UNSET, alias="CompressionFormat")
    """The compression format. If no value is specified, the default is UNCOMPRESSED."""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="EncryptionConfiguration")
    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )
    processing_configuration: Optional[ProcessingConfiguration] = Field(default=UNSET, alias="ProcessingConfiguration")
    s3_backup_mode: Optional[S3BackupModeWithoutAllDocumentsOrStr] = Field(default=UNSET, alias="S3BackupMode")
    """You can update a Firehose stream to enable Amazon S3 backup if it is disabled. If backup is enabled, you can't
    update the Firehose stream to disable it."""

    s3_backup_update: Optional[S3DestinationUpdate] = Field(default=UNSET, alias="S3BackupUpdate")
    data_format_conversion_configuration: Optional[DataFormatConversionConfiguration] = Field(
        default=UNSET, alias="DataFormatConversionConfiguration"
    )
    dynamic_partitioning_configuration: Optional[DynamicPartitioningConfiguration] = Field(
        default=UNSET, alias="DynamicPartitioningConfiguration"
    )
    file_extension: Optional[str] = Field(default=UNSET, alias="FileExtension")
    """Specify a file extension. It will override the default file extension"""

    custom_time_zone: Optional[str] = Field(default=UNSET, alias="CustomTimeZone")
    """The time zone you prefer. UTC is the default."""


class ExtendedS3DestinationUpdateDict(TypedDict):
    role_arn: NotRequired[str]
    bucket_arn: NotRequired[str]
    prefix: NotRequired[str]
    error_output_prefix: NotRequired[str]
    buffering_hints: NotRequired[BufferingHintsDict]
    compression_format: NotRequired[CompressionFormatVariantZivqhvOrStr]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    s3_backup_mode: NotRequired[S3BackupModeWithoutAllDocumentsOrStr]
    s3_backup_update: NotRequired[S3DestinationUpdateDict]
    data_format_conversion_configuration: NotRequired[DataFormatConversionConfigurationDict]
    dynamic_partitioning_configuration: NotRequired[DynamicPartitioningConfigurationDict]
    file_extension: NotRequired[str]
    custom_time_zone: NotRequired[str]
