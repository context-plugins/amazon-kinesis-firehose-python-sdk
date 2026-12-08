from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SchemaConfiguration(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """The role that Firehose can use to access Amazon Web Services Glue. This role must be in the same account you use
    for Firehose. Cross-account roles aren't allowed. If the SchemaConfiguration request parameter is used as part of
    invoking the CreateDeliveryStream API, then the RoleARN property is required and its value must be specified."""

    catalog_id: Optional[str] = Field(default=UNSET, alias="CatalogId")
    """The ID of the Amazon Web Services Glue Data Catalog. If you don't supply this, the Amazon Web Services account ID
    is used by default."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """Specifies the name of the Amazon Web Services Glue database that contains the schema for the output data. If the
    SchemaConfiguration request parameter is used as part of invoking the CreateDeliveryStream API, then the
    DatabaseName property is required and its value must be specified."""

    table_name: Optional[str] = Field(default=UNSET, alias="TableName")
    """Specifies the Amazon Web Services Glue table that contains the column information that constitutes your data
    schema. If the SchemaConfiguration request parameter is used as part of invoking the CreateDeliveryStream API, then
    the TableName property is required and its value must be specified."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """If you don't specify an Amazon Web Services Region, the default is the current Region."""

    version_id: Optional[str] = Field(default=UNSET, alias="VersionId")
    """Specifies the table version for the output data schema. If you don't specify this version ID, or if you set it to
    LATEST, Firehose uses the most recent version. This means that any updates to the table are automatically picked
    up."""


class SchemaConfigurationDict(TypedDict):
    role_arn: NotRequired[str]
    catalog_id: NotRequired[str]
    database_name: NotRequired[str]
    table_name: NotRequired[str]
    region: NotRequired[str]
    version_id: NotRequired[str]
