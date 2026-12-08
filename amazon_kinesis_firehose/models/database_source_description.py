from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .database_column_list import DatabaseColumnList, DatabaseColumnListDict
from .database_list import DatabaseList, DatabaseListDict
from .database_snapshot_info import DatabaseSnapshotInfo, DatabaseSnapshotInfoDict
from .database_source_authentication_configuration import (
    DatabaseSourceAuthenticationConfiguration,
    DatabaseSourceAuthenticationConfigurationDict,
)
from .database_source_vpc_configuration import DatabaseSourceVpcConfiguration, DatabaseSourceVpcConfigurationDict
from .database_table_list import DatabaseTableList, DatabaseTableListDict
from .enums.ssl_mode import SslModeOrStr
from .enums.type_my_sql import TypeMySqlOrStr


class DatabaseSourceDescription(SdkBaseModel):
    type_: Optional[TypeMySqlOrStr] = Field(default=UNSET, alias="Type")
    """The type of database engine. This can be one of the following values. MySQL PostgreSQL Amazon Data Firehose is in
    preview release and is subject to change."""

    endpoint: Optional[str] = Field(default=UNSET, alias="Endpoint")
    """The endpoint of the database server. Amazon Data Firehose is in preview release and is subject to change."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port of the database. This can be one of the following values. 3306 for MySQL database type 5432 for
    PostgreSQL database type Amazon Data Firehose is in preview release and is subject to change."""

    ssl_mode: Optional[SslModeOrStr] = Field(default=UNSET, alias="SSLMode")
    """The mode to enable or disable SSL when Firehose connects to the database endpoint. Amazon Data Firehose is in
    preview release and is subject to change."""

    databases: Optional[DatabaseList] = Field(default=UNSET, alias="Databases")
    tables: Optional[DatabaseTableList] = Field(default=UNSET, alias="Tables")
    columns: Optional[DatabaseColumnList] = Field(default=UNSET, alias="Columns")
    surrogate_keys: Optional[list[str]] = Field(default=UNSET, alias="SurrogateKeys")
    """The optional list of table and column names used as unique key columns when taking snapshot if the tables don’t
    have primary keys configured. Amazon Data Firehose is in preview release and is subject to change."""

    snapshot_watermark_table: Optional[str] = Field(default=UNSET, alias="SnapshotWatermarkTable")
    """The fully qualified name of the table in source database endpoint that Firehose uses to track snapshot progress.
    Amazon Data Firehose is in preview release and is subject to change."""

    snapshot_info: Optional[list[DatabaseSnapshotInfo]] = Field(default=UNSET, alias="SnapshotInfo")
    """The structure that describes the snapshot information of a table in source database endpoint that Firehose reads.
    Amazon Data Firehose is in preview release and is subject to change."""

    database_source_authentication_configuration: Optional[DatabaseSourceAuthenticationConfiguration] = Field(
        default=UNSET, alias="DatabaseSourceAuthenticationConfiguration"
    )
    database_source_vpc_configuration: Optional[DatabaseSourceVpcConfiguration] = Field(
        default=UNSET, alias="DatabaseSourceVPCConfiguration"
    )


class DatabaseSourceDescriptionDict(TypedDict):
    type_: NotRequired[TypeMySqlOrStr]
    endpoint: NotRequired[str]
    port: NotRequired[int]
    ssl_mode: NotRequired[SslModeOrStr]
    databases: NotRequired[DatabaseListDict]
    tables: NotRequired[DatabaseTableListDict]
    columns: NotRequired[DatabaseColumnListDict]
    surrogate_keys: NotRequired[list[str]]
    snapshot_watermark_table: NotRequired[str]
    snapshot_info: NotRequired[list[DatabaseSnapshotInfoDict]]
    database_source_authentication_configuration: NotRequired[DatabaseSourceAuthenticationConfigurationDict]
    database_source_vpc_configuration: NotRequired[DatabaseSourceVpcConfigurationDict]
