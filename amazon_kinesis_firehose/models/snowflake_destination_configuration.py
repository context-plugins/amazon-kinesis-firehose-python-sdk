from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .enums.data_loading_option import DataLoadingOptionOrStr
from .enums.s3_backup_mode_failed_data_only import S3BackupModeFailedDataOnlyOrStr
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .s3_destination_configuration import S3DestinationConfiguration, S3DestinationConfigurationDict
from .secrets_manager_configuration import SecretsManagerConfiguration, SecretsManagerConfigurationDict
from .snowflake_buffering_hints import SnowflakeBufferingHints, SnowflakeBufferingHintsDict
from .snowflake_retry_options import SnowflakeRetryOptions, SnowflakeRetryOptionsDict
from .snowflake_role_configuration import SnowflakeRoleConfiguration, SnowflakeRoleConfigurationDict
from .snowflake_vpc_configuration import SnowflakeVpcConfiguration, SnowflakeVpcConfigurationDict


class SnowflakeDestinationConfiguration(SdkBaseModel):
    account_url: str = Field(alias="AccountUrl")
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

    database: str = Field(alias="Database")
    """All data in Snowflake is maintained in databases."""

    schema_value: str = Field(alias="Schema")
    """Each database consists of one or more schemas, which are logical groupings of database objects, such as tables
    and views"""

    table: str = Field(alias="Table")
    """All data in Snowflake is stored in database tables, logically structured as collections of columns and rows."""

    snowflake_role_configuration: Optional[SnowflakeRoleConfiguration] = Field(
        default=UNSET, alias="SnowflakeRoleConfiguration"
    )
    data_loading_option: Optional[DataLoadingOptionOrStr] = Field(default=UNSET, alias="DataLoadingOption")
    """Choose to load JSON keys mapped to table column names or choose to split the JSON payload where content is mapped
    to a record content column and source metadata is mapped to a record metadata column."""

    meta_data_column_name: Optional[str] = Field(default=UNSET, alias="MetaDataColumnName")
    """Specify a column name in the table, where the metadata information has to be loaded. When you enable this field,
    you will see the following column in the snowflake table, which differs based on the source type. For Direct PUT as
    source { "firehoseDeliveryStreamName" : "streamname", "IngestionTime" : "timestamp" } For Kinesis Data Stream as
    source "kinesisStreamName" : "streamname", "kinesisShardId" : "Id", "kinesisPartitionKey" : "key",
    "kinesisSequenceNumber" : "1234", "subsequenceNumber" : "2334", "IngestionTime" : "timestamp" }"""

    content_column_name: Optional[str] = Field(default=UNSET, alias="ContentColumnName")
    """The name of the record content column."""

    snowflake_vpc_configuration: Optional[SnowflakeVpcConfiguration] = Field(
        default=UNSET, alias="SnowflakeVpcConfiguration"
    )
    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )
    processing_configuration: Optional[ProcessingConfiguration] = Field(default=UNSET, alias="ProcessingConfiguration")
    role_arn: str = Field(alias="RoleARN")
    """The Amazon Resource Name (ARN) of the Snowflake role"""

    retry_options: Optional[SnowflakeRetryOptions] = Field(default=UNSET, alias="RetryOptions")
    s3_backup_mode: Optional[S3BackupModeFailedDataOnlyOrStr] = Field(default=UNSET, alias="S3BackupMode")
    """Choose an S3 backup mode"""

    s3_configuration: S3DestinationConfiguration = Field(alias="S3Configuration")
    secrets_manager_configuration: Optional[SecretsManagerConfiguration] = Field(
        default=UNSET, alias="SecretsManagerConfiguration"
    )
    buffering_hints: Optional[SnowflakeBufferingHints] = Field(default=UNSET, alias="BufferingHints")


class SnowflakeDestinationConfigurationDict(TypedDict):
    account_url: str
    private_key: NotRequired[str]
    key_passphrase: NotRequired[str]
    user: NotRequired[str]
    database: str
    schema_value: str
    table: str
    snowflake_role_configuration: NotRequired[SnowflakeRoleConfigurationDict]
    data_loading_option: NotRequired[DataLoadingOptionOrStr]
    meta_data_column_name: NotRequired[str]
    content_column_name: NotRequired[str]
    snowflake_vpc_configuration: NotRequired[SnowflakeVpcConfigurationDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    role_arn: str
    retry_options: NotRequired[SnowflakeRetryOptionsDict]
    s3_backup_mode: NotRequired[S3BackupModeFailedDataOnlyOrStr]
    s3_configuration: S3DestinationConfigurationDict
    secrets_manager_configuration: NotRequired[SecretsManagerConfigurationDict]
    buffering_hints: NotRequired[SnowflakeBufferingHintsDict]
