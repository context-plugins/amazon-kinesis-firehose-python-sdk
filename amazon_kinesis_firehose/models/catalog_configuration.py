from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CatalogConfiguration(SdkBaseModel):
    catalog_arn: Optional[str] = Field(default=UNSET, alias="CatalogARN")
    """Specifies the Glue catalog ARN identifier of the destination Apache Iceberg Tables. You must specify the ARN in
    the format arn:aws:glue:region:account-id:catalog."""

    warehouse_location: Optional[str] = Field(default=UNSET, alias="WarehouseLocation")
    """The warehouse location for Apache Iceberg tables. You must configure this when schema evolution and table
    creation is enabled. Amazon Data Firehose is in preview release and is subject to change."""


class CatalogConfigurationDict(TypedDict):
    catalog_arn: NotRequired[str]
    warehouse_location: NotRequired[str]
