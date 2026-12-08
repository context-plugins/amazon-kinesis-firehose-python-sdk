from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .buffering_hints import BufferingHints, BufferingHintsDict
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .enums.compression_format import CompressionFormatOrStr


class S3DestinationUpdate(SdkBaseModel):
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
    compression_format: Optional[CompressionFormatOrStr] = Field(default=UNSET, alias="CompressionFormat")
    """The compression format. If no value is specified, the default is UNCOMPRESSED. The compression formats SNAPPY or
    ZIP cannot be specified for Amazon Redshift destinations because they are not supported by the Amazon Redshift COPY
    operation that reads from the S3 bucket."""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="EncryptionConfiguration")
    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )


class S3DestinationUpdateDict(TypedDict):
    role_arn: NotRequired[str]
    bucket_arn: NotRequired[str]
    prefix: NotRequired[str]
    error_output_prefix: NotRequired[str]
    buffering_hints: NotRequired[BufferingHintsDict]
    compression_format: NotRequired[CompressionFormatOrStr]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
