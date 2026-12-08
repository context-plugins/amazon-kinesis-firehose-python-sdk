from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .enums.data_loading_option_snowflake_destination_update import DataLoadingOptionSnowflakeDestinationUpdateOrStr
from .enums.s3_backup_mode_snowflake_destination_update import S3BackupModeSnowflakeDestinationUpdateOrStr
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .s3_destination_update import S3DestinationUpdate, S3DestinationUpdateDict
from .secrets_manager_configuration import SecretsManagerConfiguration, SecretsManagerConfigurationDict
from .snowflake_buffering_hints import SnowflakeBufferingHints, SnowflakeBufferingHintsDict
from .snowflake_retry_options import SnowflakeRetryOptions, SnowflakeRetryOptionsDict
from .snowflake_role_configuration import SnowflakeRoleConfiguration, SnowflakeRoleConfigurationDict


class SnowflakeDestinationUpdate(SdkBaseModel):
    account_url: Optional[str] = Field(default=UNSET, alias="AccountUrl")
    """URL for accessing your Snowflake account. This URL must include your account identifier. Note that the protocol
    (https://) and port number are optional."""

    private_key: Optional[str] = Field(default=UNSET, alias="PrivateKey")
    """The private key used to encrypt your Snowflake client. For information, see Using Key Pair Authentication & Key
    Rotation."""

    key_passphrase: Optional[str] = Field(default=UNSET, alias="KeyPassphrase")
    """Passphrase to decrypt the private key when the key is encrypted. For information, see Using Key Pair
    Authentication & Key Rotation."""

    user: Optional[str] = Field(default=UNSET, alias="User")
    """User login name for the Snowflake account."""

    database: Optional[str] = Field(default=UNSET, alias="Database")
    """All data in Snowflake is maintained in databases."""

    schema_value: Optional[str] = Field(default=UNSET, alias="Schema")
    """Each database consists of one or more schemas, which are logical groupings of database objects, such as tables
    and views"""

    table: Optional[str] = Field(default=UNSET, alias="Table")
    """All data in Snowflake is stored in database tables, logically structured as collections of columns and rows."""

    snowflake_role_configuration: Optional[SnowflakeRoleConfiguration] = Field(
        default=UNSET, alias="SnowflakeRoleConfiguration"
    )
    data_loading_option: Optional[DataLoadingOptionSnowflakeDestinationUpdateOrStr] = Field(
        default=UNSET, alias="DataLoadingOption"
    )
    """JSON keys mapped to table column names or choose to split the JSON payload where content is mapped to a record
    content column and source metadata is mapped to a record metadata column."""

    meta_data_column_name: Optional[str] = Field(default=UNSET, alias="MetaDataColumnName")
    """The name of the record metadata column"""

    content_column_name: Optional[str] = Field(default=UNSET, alias="ContentColumnName")
    """The name of the content metadata column"""

    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )
    processing_configuration: Optional[ProcessingConfiguration] = Field(default=UNSET, alias="ProcessingConfiguration")
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The Amazon Resource Name (ARN) of the Snowflake role"""

    retry_options: Optional[SnowflakeRetryOptions] = Field(default=UNSET, alias="RetryOptions")
    s3_backup_mode: Optional[S3BackupModeSnowflakeDestinationUpdateOrStr] = Field(default=UNSET, alias="S3BackupMode")
    """Choose an S3 backup mode. Once you set the mode as AllData, you can not change it to FailedDataOnly."""

    s3_update: Optional[S3DestinationUpdate] = Field(default=UNSET, alias="S3Update")
    secrets_manager_configuration: Optional[SecretsManagerConfiguration] = Field(
        default=UNSET, alias="SecretsManagerConfiguration"
    )
    buffering_hints: Optional[SnowflakeBufferingHints] = Field(default=UNSET, alias="BufferingHints")


class SnowflakeDestinationUpdateDict(TypedDict):
    account_url: NotRequired[str]
    private_key: NotRequired[str]
    key_passphrase: NotRequired[str]
    user: NotRequired[str]
    database: NotRequired[str]
    schema_value: NotRequired[str]
    table: NotRequired[str]
    snowflake_role_configuration: NotRequired[SnowflakeRoleConfigurationDict]
    data_loading_option: NotRequired[DataLoadingOptionSnowflakeDestinationUpdateOrStr]
    meta_data_column_name: NotRequired[str]
    content_column_name: NotRequired[str]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    role_arn: NotRequired[str]
    retry_options: NotRequired[SnowflakeRetryOptionsDict]
    s3_backup_mode: NotRequired[S3BackupModeSnowflakeDestinationUpdateOrStr]
    s3_update: NotRequired[S3DestinationUpdateDict]
    secrets_manager_configuration: NotRequired[SecretsManagerConfigurationDict]
    buffering_hints: NotRequired[SnowflakeBufferingHintsDict]
