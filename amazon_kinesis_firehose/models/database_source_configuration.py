from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .database_column_list import DatabaseColumnList, DatabaseColumnListDict
from .database_list import DatabaseList, DatabaseListDict
from .database_source_authentication_configuration import (
    DatabaseSourceAuthenticationConfiguration,
    DatabaseSourceAuthenticationConfigurationDict,
)
from .database_source_vpc_configuration import DatabaseSourceVpcConfiguration, DatabaseSourceVpcConfigurationDict
from .database_table_list import DatabaseTableList, DatabaseTableListDict
from .enums.ssl_mode import SslModeOrStr
from .enums.type_my_sql import TypeMySqlOrStr


class DatabaseSourceConfiguration(SdkBaseModel):
    type_: TypeMySqlOrStr = Field(alias="Type")
    """The type of database engine. This can be one of the following values. MySQL PostgreSQL Amazon Data Firehose is in
    preview release and is subject to change."""

    endpoint: str = Field(alias="Endpoint")
    """The endpoint of the database server. Amazon Data Firehose is in preview release and is subject to change."""

    port: int = Field(alias="Port")
    """The port of the database. This can be one of the following values. 3306 for MySQL database type 5432 for
    PostgreSQL database type Amazon Data Firehose is in preview release and is subject to change."""

    ssl_mode: Optional[SslModeOrStr] = Field(default=UNSET, alias="SSLMode")
    """The mode to enable or disable SSL when Firehose connects to the database endpoint. Amazon Data Firehose is in
    preview release and is subject to change."""

    databases: DatabaseList = Field(alias="Databases")
    tables: DatabaseTableList = Field(alias="Tables")
    columns: Optional[DatabaseColumnList] = Field(default=UNSET, alias="Columns")
    surrogate_keys: Optional[list[str]] = Field(default=UNSET, alias="SurrogateKeys")
    """The optional list of table and column names used as unique key columns when taking snapshot if the tables don’t
    have primary keys configured. Amazon Data Firehose is in preview release and is subject to change."""

    snapshot_watermark_table: str = Field(alias="SnapshotWatermarkTable")
    """The fully qualified name of the table in source database endpoint that Firehose uses to track snapshot progress.
    Amazon Data Firehose is in preview release and is subject to change."""

    database_source_authentication_configuration: DatabaseSourceAuthenticationConfiguration = Field(
        alias="DatabaseSourceAuthenticationConfiguration"
    )
    database_source_vpc_configuration: DatabaseSourceVpcConfiguration = Field(alias="DatabaseSourceVPCConfiguration")


class DatabaseSourceConfigurationDict(TypedDict):
    type_: TypeMySqlOrStr
    endpoint: str
    port: int
    ssl_mode: NotRequired[SslModeOrStr]
    databases: DatabaseListDict
    tables: DatabaseTableListDict
    columns: NotRequired[DatabaseColumnListDict]
    surrogate_keys: NotRequired[list[str]]
    snapshot_watermark_table: str
    database_source_authentication_configuration: DatabaseSourceAuthenticationConfigurationDict
    database_source_vpc_configuration: DatabaseSourceVpcConfigurationDict
