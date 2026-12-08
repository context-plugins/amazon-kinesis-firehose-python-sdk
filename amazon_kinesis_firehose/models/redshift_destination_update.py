from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .copy_command import CopyCommand, CopyCommandDict
from .enums.s3_backup_mode_without_all_documents import S3BackupModeWithoutAllDocumentsOrStr
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .redshift_retry_options import RedshiftRetryOptions, RedshiftRetryOptionsDict
from .s3_destination_update import S3DestinationUpdate, S3DestinationUpdateDict
from .secrets_manager_configuration import SecretsManagerConfiguration, SecretsManagerConfigurationDict


class RedshiftDestinationUpdate(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The Amazon Resource Name (ARN) of the Amazon Web Services credentials. For more information, see Amazon Resource
    Names (ARNs) and Amazon Web Services Service Namespaces."""

    cluster_jdbcurl: Optional[str] = Field(default=UNSET, alias="ClusterJDBCURL")
    """The database connection string."""

    copy_command: Optional[CopyCommand] = Field(default=UNSET, alias="CopyCommand")
    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The name of the user."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """The user password."""

    retry_options: Optional[RedshiftRetryOptions] = Field(default=UNSET, alias="RetryOptions")
    s3_update: Optional[S3DestinationUpdate] = Field(default=UNSET, alias="S3Update")
    processing_configuration: Optional[ProcessingConfiguration] = Field(default=UNSET, alias="ProcessingConfiguration")
    s3_backup_mode: Optional[S3BackupModeWithoutAllDocumentsOrStr] = Field(default=UNSET, alias="S3BackupMode")
    """You can update a Firehose stream to enable Amazon S3 backup if it is disabled. If backup is enabled, you can't
    update the Firehose stream to disable it."""

    s3_backup_update: Optional[S3DestinationUpdate] = Field(default=UNSET, alias="S3BackupUpdate")
    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )
    secrets_manager_configuration: Optional[SecretsManagerConfiguration] = Field(
        default=UNSET, alias="SecretsManagerConfiguration"
    )


class RedshiftDestinationUpdateDict(TypedDict):
    role_arn: NotRequired[str]
    cluster_jdbcurl: NotRequired[str]
    copy_command: NotRequired[CopyCommandDict]
    username: NotRequired[str]
    password: NotRequired[str]
    retry_options: NotRequired[RedshiftRetryOptionsDict]
    s3_update: NotRequired[S3DestinationUpdateDict]
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    s3_backup_mode: NotRequired[S3BackupModeWithoutAllDocumentsOrStr]
    s3_backup_update: NotRequired[S3DestinationUpdateDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    secrets_manager_configuration: NotRequired[SecretsManagerConfigurationDict]
