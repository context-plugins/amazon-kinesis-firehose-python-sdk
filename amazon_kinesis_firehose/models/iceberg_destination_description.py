from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .buffering_hints import BufferingHints, BufferingHintsDict
from .catalog_configuration import CatalogConfiguration, CatalogConfigurationDict
from .cloud_watch_logging_options import CloudWatchLoggingOptions, CloudWatchLoggingOptionsDict
from .destination_table_configuration import DestinationTableConfiguration, DestinationTableConfigurationDict
from .enums.s3_backup_mode_without_failed_documents_only import S3BackupModeWithoutFailedDocumentsOnlyOrStr
from .processing_configuration import ProcessingConfiguration, ProcessingConfigurationDict
from .retry_options_model import RetryOptionsModel, RetryOptionsModelDict
from .s3_destination_description import S3DestinationDescription, S3DestinationDescriptionDict
from .schema_evolution_configuration import SchemaEvolutionConfiguration, SchemaEvolutionConfigurationDict
from .table_creation_configuration import TableCreationConfiguration, TableCreationConfigurationDict


class IcebergDestinationDescription(SdkBaseModel):
    destination_table_configuration_list: Optional[list[DestinationTableConfiguration]] = Field(
        default=UNSET, alias="DestinationTableConfigurationList"
    )
    """Provides a list of DestinationTableConfigurations which Firehose uses to deliver data to Apache Iceberg Tables.
    Firehose will write data with insert if table specific configuration is not provided here."""

    schema_evolution_configuration: Optional[SchemaEvolutionConfiguration] = Field(
        default=UNSET, alias="SchemaEvolutionConfiguration"
    )
    table_creation_configuration: Optional[TableCreationConfiguration] = Field(
        default=UNSET, alias="TableCreationConfiguration"
    )
    buffering_hints: Optional[BufferingHints] = Field(default=UNSET, alias="BufferingHints")
    cloud_watch_logging_options: Optional[CloudWatchLoggingOptions] = Field(
        default=UNSET, alias="CloudWatchLoggingOptions"
    )
    processing_configuration: Optional[ProcessingConfiguration] = Field(default=UNSET, alias="ProcessingConfiguration")
    s3_backup_mode: Optional[S3BackupModeWithoutFailedDocumentsOnlyOrStr] = Field(default=UNSET, alias="S3BackupMode")
    """Describes how Firehose will backup records. Currently,Firehose only supports FailedDataOnly."""

    retry_options: Optional[RetryOptionsModel] = Field(default=UNSET, alias="RetryOptions")
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The Amazon Resource Name (ARN) of the IAM role to be assumed by Firehose for calling Apache Iceberg Tables."""

    append_only: Optional[bool] = Field(default=UNSET, alias="AppendOnly")
    """Describes whether all incoming data for this delivery stream will be append only (inserts only and not for
    updates and deletes) for Iceberg delivery. This feature is only applicable for Apache Iceberg Tables. The default
    value is false. If you set this value to true, Firehose automatically increases the throughput limit of a stream
    based on the throttling levels of the stream. If you set this parameter to true for a stream with updates and
    deletes, you will see out of order delivery."""

    catalog_configuration: Optional[CatalogConfiguration] = Field(default=UNSET, alias="CatalogConfiguration")
    s3_destination_description: Optional[S3DestinationDescription] = Field(
        default=UNSET, alias="S3DestinationDescription"
    )


class IcebergDestinationDescriptionDict(TypedDict):
    destination_table_configuration_list: NotRequired[list[DestinationTableConfigurationDict]]
    schema_evolution_configuration: NotRequired[SchemaEvolutionConfigurationDict]
    table_creation_configuration: NotRequired[TableCreationConfigurationDict]
    buffering_hints: NotRequired[BufferingHintsDict]
    cloud_watch_logging_options: NotRequired[CloudWatchLoggingOptionsDict]
    processing_configuration: NotRequired[ProcessingConfigurationDict]
    s3_backup_mode: NotRequired[S3BackupModeWithoutFailedDocumentsOnlyOrStr]
    retry_options: NotRequired[RetryOptionsModelDict]
    role_arn: NotRequired[str]
    append_only: NotRequired[bool]
    catalog_configuration: NotRequired[CatalogConfigurationDict]
    s3_destination_description: NotRequired[S3DestinationDescriptionDict]
