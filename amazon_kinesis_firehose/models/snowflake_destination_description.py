from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .enums.data_loading_option import DataLoadingOptionOrStr
from .enums.s3_backup_mode_failed_data_only import S3BackupModeFailedDataOnlyOrStr
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .s3_destination_description import S3DestinationDescription, S3DestinationDescriptionDict
from .secrets_manager_configuration import SecretsManagerConfiguration, SecretsManagerConfigurationDict
from .snowflake_buffering_hints import SnowflakeBufferingHints, SnowflakeBufferingHintsDict
from .snowflake_retry_options import SnowflakeRetryOptions, SnowflakeRetryOptionsDict
from .snowflake_role_configuration import SnowflakeRoleConfiguration, SnowflakeRoleConfigurationDict
from .snowflake_vpc_configuration import SnowflakeVpcConfiguration, SnowflakeVpcConfigurationDict


class SnowflakeDestinationDescription(SdkBaseModel):
    account_url: Optional[str] = Field(default=UNSET, alias="AccountUrl")
    """URL for accessing your Snowflake account. This URL must include your account identifier. Note that the protocol
    (https://) and port number are optional."""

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
    data_loading_option: Optional[DataLoadingOptionOrStr] = Field(default=UNSET, alias="DataLoadingOption")
    """Choose to load JSON keys mapped to table column names or choose to split the JSON payload where content is mapped
    to a record content column and source metadata is mapped to a record metadata column."""

    meta_data_column_name: Optional[str] = Field(default=UNSET, alias="MetaDataColumnName")
    """The name of the record metadata column"""

    content_column_name: Optional[str] = Field(default=UNSET, alias="ContentColumnName")
    """The name of the record content column"""

    snowflake_vpc_configuration: Optional[SnowflakeVpcConfiguration] = Field(
        default=UNSET, alias="SnowflakeVpcConfiguration"
    )
    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )
    processing_configuration: Optional[ProcessingConfiguration] = Field(default=UNSET, alias="ProcessingConfiguration")
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The Amazon Resource Name (ARN) of the Snowflake role"""

    retry_options: Optional[SnowflakeRetryOptions] = Field(default=UNSET, alias="RetryOptions")
    s3_backup_mode: Optional[S3BackupModeFailedDataOnlyOrStr] = Field(default=UNSET, alias="S3BackupMode")
    """Choose an S3 backup mode"""

    s3_destination_description: Optional[S3DestinationDescription] = Field(
        default=UNSET, alias="S3DestinationDescription"
    )
    secrets_manager_configuration: Optional[SecretsManagerConfiguration] = Field(
        default=UNSET, alias="SecretsManagerConfiguration"
    )
    buffering_hints: Optional[SnowflakeBufferingHints] = Field(default=UNSET, alias="BufferingHints")


class SnowflakeDestinationDescriptionDict(TypedDict):
    account_url: NotRequired[str]
    user: NotRequired[str]
    database: NotRequired[str]
    schema_value: NotRequired[str]
    table: NotRequired[str]
    snowflake_role_configuration: NotRequired[SnowflakeRoleConfigurationDict]
    data_loading_option: NotRequired[DataLoadingOptionOrStr]
    meta_data_column_name: NotRequired[str]
    content_column_name: NotRequired[str]
    snowflake_vpc_configuration: NotRequired[SnowflakeVpcConfigurationDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    role_arn: NotRequired[str]
    retry_options: NotRequired[SnowflakeRetryOptionsDict]
    s3_backup_mode: NotRequired[S3BackupModeFailedDataOnlyOrStr]
    s3_destination_description: NotRequired[S3DestinationDescriptionDict]
    secrets_manager_configuration: NotRequired[SecretsManagerConfigurationDict]
    buffering_hints: NotRequired[SnowflakeBufferingHintsDict]
