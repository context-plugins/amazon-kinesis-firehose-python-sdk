from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .partition_spec import PartitionSpec, PartitionSpecDict


class DestinationTableConfiguration(SdkBaseModel):
    destination_table_name: str = Field(alias="DestinationTableName")
    """Specifies the name of the Apache Iceberg Table."""

    destination_database_name: str = Field(alias="DestinationDatabaseName")
    """The name of the Apache Iceberg database."""

    unique_keys: Optional[list[str]] = Field(default=UNSET, alias="UniqueKeys")
    """A list of unique keys for a given Apache Iceberg table. Firehose will use these for running Create, Update, or
    Delete operations on the given Iceberg table."""

    partition_spec: Optional[PartitionSpec] = Field(default=UNSET, alias="PartitionSpec")
    s3_error_output_prefix: Optional[str] = Field(default=UNSET, alias="S3ErrorOutputPrefix")
    """The table specific S3 error output prefix. All the errors that occurred while delivering to this table will be
    prefixed with this value in S3 destination."""


class DestinationTableConfigurationDict(TypedDict):
    destination_table_name: str
    destination_database_name: str
    unique_keys: NotRequired[list[str]]
    partition_spec: NotRequired[PartitionSpecDict]
    s3_error_output_prefix: NotRequired[str]
