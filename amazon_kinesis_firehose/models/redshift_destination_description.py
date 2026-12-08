from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .copy_command import CopyCommand, CopyCommandDict
from .enums.s3_backup_mode_enabled import S3BackupModeEnabledOrStr
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .redshift_retry_options import RedshiftRetryOptions, RedshiftRetryOptionsDict
from .s3_destination_description import S3DestinationDescription, S3DestinationDescriptionDict
from .secrets_manager_configuration import SecretsManagerConfiguration, SecretsManagerConfigurationDict


class RedshiftDestinationDescription(SdkBaseModel):
    role_arn: str = Field(alias="RoleARN")
    """The Amazon Resource Name (ARN) of the Amazon Web Services credentials. For more information, see Amazon Resource
    Names (ARNs) and Amazon Web Services Service Namespaces."""

    cluster_jdbcurl: str = Field(alias="ClusterJDBCURL")
    """The database connection string."""

    copy_command: CopyCommand = Field(alias="CopyCommand")
    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The name of the user."""

    retry_options: Optional[RedshiftRetryOptions] = Field(default=UNSET, alias="RetryOptions")
    s3_destination_description: S3DestinationDescription = Field(alias="S3DestinationDescription")
    processing_configuration: Optional[ProcessingConfiguration] = Field(default=UNSET, alias="ProcessingConfiguration")
    s3_backup_mode: Optional[S3BackupModeEnabledOrStr] = Field(default=UNSET, alias="S3BackupMode")
    """The Amazon S3 backup mode."""

    s3_backup_description: Optional[S3DestinationDescription] = Field(default=UNSET, alias="S3BackupDescription")
    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )
    secrets_manager_configuration: Optional[SecretsManagerConfiguration] = Field(
        default=UNSET, alias="SecretsManagerConfiguration"
    )


class RedshiftDestinationDescriptionDict(TypedDict):
    role_arn: str
    cluster_jdbcurl: str
    copy_command: CopyCommandDict
    username: NotRequired[str]
    retry_options: NotRequired[RedshiftRetryOptionsDict]
    s3_destination_description: S3DestinationDescriptionDict
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    s3_backup_mode: NotRequired[S3BackupModeEnabledOrStr]
    s3_backup_description: NotRequired[S3DestinationDescriptionDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    secrets_manager_configuration: NotRequired[SecretsManagerConfigurationDict]
