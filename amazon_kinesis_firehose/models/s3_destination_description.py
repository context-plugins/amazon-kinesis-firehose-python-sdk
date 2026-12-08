from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .buffering_hints import BufferingHints, BufferingHintsDict
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .enums.compression_format_variant_zivqhv import CompressionFormatVariantZivqhvOrStr


class S3DestinationDescription(SdkBaseModel):
    role_arn: str = Field(alias="RoleARN")
    """The Amazon Resource Name (ARN) of the Amazon Web Services credentials. For more information, see Amazon Resource
    Names (ARNs) and Amazon Web Services Service Namespaces."""

    bucket_arn: str = Field(alias="BucketARN")
    """The ARN of the S3 bucket. For more information, see Amazon Resource Names (ARNs) and Amazon Web Services Service
    Namespaces."""

    prefix: Optional[str] = Field(default=UNSET, alias="Prefix")
    """The "YYYY/MM/DD/HH" time format prefix is automatically used for delivered Amazon S3 files. You can also specify
    a custom prefix, as described in Custom Prefixes for Amazon S3 Objects."""

    error_output_prefix: Optional[str] = Field(default=UNSET, alias="ErrorOutputPrefix")
    """A prefix that Firehose evaluates and adds to failed records before writing them to S3. This prefix appears
    immediately following the bucket name. For information about how to specify this prefix, see Custom Prefixes for
    Amazon S3 Objects."""

    buffering_hints: BufferingHints = Field(alias="BufferingHints")
    compression_format: CompressionFormatVariantZivqhvOrStr = Field(alias="CompressionFormat")
    """The compression format. If no value is specified, the default is UNCOMPRESSED."""

    encryption_configuration: EncryptionConfiguration = Field(alias="EncryptionConfiguration")
    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )


class S3DestinationDescriptionDict(TypedDict):
    role_arn: str
    bucket_arn: str
    prefix: NotRequired[str]
    error_output_prefix: NotRequired[str]
    buffering_hints: BufferingHintsDict
    compression_format: CompressionFormatVariantZivqhvOrStr
    encryption_configuration: EncryptionConfigurationDict
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
