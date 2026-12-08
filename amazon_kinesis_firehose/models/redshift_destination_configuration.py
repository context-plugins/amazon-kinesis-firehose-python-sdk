from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .copy_command import CopyCommand, CopyCommandDict
from .enums.s3_backup_mode_disabled import S3BackupModeDisabledOrStr
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .redshift_retry_options import RedshiftRetryOptions, RedshiftRetryOptionsDict
from .s3_destination_configuration import S3DestinationConfiguration, S3DestinationConfigurationDict
from .secrets_manager_configuration import SecretsManagerConfiguration, SecretsManagerConfigurationDict


class RedshiftDestinationConfiguration(SdkBaseModel):
    role_arn: str = Field(alias="RoleARN")
    """The Amazon Resource Name (ARN) of the Amazon Web Services credentials. For more information, see Amazon Resource
    Names (ARNs) and Amazon Web Services Service Namespaces."""

    cluster_jdbcurl: str = Field(alias="ClusterJDBCURL")
    """The database connection string."""

    copy_command: CopyCommand = Field(alias="CopyCommand")
    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The name of the user."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """The user password."""

    retry_options: Optional[RedshiftRetryOptions] = Field(default=UNSET, alias="RetryOptions")
    s3_configuration: S3DestinationConfiguration = Field(alias="S3Configuration")
    processing_configuration: Optional[ProcessingConfiguration] = Field(default=UNSET, alias="ProcessingConfiguration")
    s3_backup_mode: Optional[S3BackupModeDisabledOrStr] = Field(default=UNSET, alias="S3BackupMode")
    """The Amazon S3 backup mode. After you create a Firehose stream, you can update it to enable Amazon S3 backup if it
    is disabled. If backup is enabled, you can't update the Firehose stream to disable it."""

    s3_backup_configuration: Optional[S3DestinationConfiguration] = Field(default=UNSET, alias="S3BackupConfiguration")
    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )
    secrets_manager_configuration: Optional[SecretsManagerConfiguration] = Field(
        default=UNSET, alias="SecretsManagerConfiguration"
    )


class RedshiftDestinationConfigurationDict(TypedDict):
    role_arn: str
    cluster_jdbcurl: str
    copy_command: CopyCommandDict
    username: NotRequired[str]
    password: NotRequired[str]
    retry_options: NotRequired[RedshiftRetryOptionsDict]
    s3_configuration: S3DestinationConfigurationDict
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    s3_backup_mode: NotRequired[S3BackupModeDisabledOrStr]
    s3_backup_configuration: NotRequired[S3DestinationConfigurationDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    secrets_manager_configuration: NotRequired[SecretsManagerConfigurationDict]
