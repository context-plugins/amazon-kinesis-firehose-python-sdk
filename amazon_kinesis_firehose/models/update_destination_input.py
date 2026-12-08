from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .amazon_open_search_serverless_destination_update import (
    AmazonOpenSearchServerlessDestinationUpdate,
    AmazonOpenSearchServerlessDestinationUpdateDict,
)
from .amazonopensearchservice_destination_update import (
    AmazonopensearchserviceDestinationUpdate,
    AmazonopensearchserviceDestinationUpdateDict,
)
from .elasticsearch_destination_update import ElasticsearchDestinationUpdate, ElasticsearchDestinationUpdateDict
from .extended_s3_destination_update import ExtendedS3DestinationUpdate, ExtendedS3DestinationUpdateDict
from .http_endpoint_destination_update import HttpEndpointDestinationUpdate, HttpEndpointDestinationUpdateDict
from .iceberg_destination_update import IcebergDestinationUpdate, IcebergDestinationUpdateDict
from .redshift_destination_update import RedshiftDestinationUpdate, RedshiftDestinationUpdateDict
from .s3_destination_update import S3DestinationUpdate, S3DestinationUpdateDict
from .snowflake_destination_update import SnowflakeDestinationUpdate, SnowflakeDestinationUpdateDict
from .splunk_destination_update import SplunkDestinationUpdate, SplunkDestinationUpdateDict


class UpdateDestinationInput(SdkBaseModel):
    delivery_stream_name: str = Field(alias="DeliveryStreamName")
    """The name of the Firehose stream."""

    current_delivery_stream_version_id: str = Field(alias="CurrentDeliveryStreamVersionId")
    """Obtain this value from the VersionId result of DeliveryStreamDescription. This value is required, and helps the
    service perform conditional operations. For example, if there is an interleaving update and this value is null, then
    the update destination fails. After the update is successful, the VersionId value is updated. The service then
    performs a merge of the old configuration with the new configuration."""

    destination_id: str = Field(alias="DestinationId")
    """The ID of the destination."""

    s3_destination_update: Optional[S3DestinationUpdate] = Field(default=UNSET, alias="S3DestinationUpdate")
    extended_s3_destination_update: Optional[ExtendedS3DestinationUpdate] = Field(
        default=UNSET, alias="ExtendedS3DestinationUpdate"
    )
    redshift_destination_update: Optional[RedshiftDestinationUpdate] = Field(
        default=UNSET, alias="RedshiftDestinationUpdate"
    )
    elasticsearch_destination_update: Optional[ElasticsearchDestinationUpdate] = Field(
        default=UNSET, alias="ElasticsearchDestinationUpdate"
    )
    amazonopensearchservice_destination_update: Optional[AmazonopensearchserviceDestinationUpdate] = Field(
        default=UNSET, alias="AmazonopensearchserviceDestinationUpdate"
    )
    splunk_destination_update: Optional[SplunkDestinationUpdate] = Field(default=UNSET, alias="SplunkDestinationUpdate")
    http_endpoint_destination_update: Optional[HttpEndpointDestinationUpdate] = Field(
        default=UNSET, alias="HttpEndpointDestinationUpdate"
    )
    amazon_open_search_serverless_destination_update: Optional[AmazonOpenSearchServerlessDestinationUpdate] = Field(
        default=UNSET, alias="AmazonOpenSearchServerlessDestinationUpdate"
    )
    snowflake_destination_update: Optional[SnowflakeDestinationUpdate] = Field(
        default=UNSET, alias="SnowflakeDestinationUpdate"
    )
    iceberg_destination_update: Optional[IcebergDestinationUpdate] = Field(
        default=UNSET, alias="IcebergDestinationUpdate"
    )


class UpdateDestinationInputDict(TypedDict):
    delivery_stream_name: str
    current_delivery_stream_version_id: str
    destination_id: str
    s3_destination_update: NotRequired[S3DestinationUpdateDict]
    extended_s3_destination_update: NotRequired[ExtendedS3DestinationUpdateDict]
    redshift_destination_update: NotRequired[RedshiftDestinationUpdateDict]
    elasticsearch_destination_update: NotRequired[ElasticsearchDestinationUpdateDict]
    amazonopensearchservice_destination_update: NotRequired[AmazonopensearchserviceDestinationUpdateDict]
    splunk_destination_update: NotRequired[SplunkDestinationUpdateDict]
    http_endpoint_destination_update: NotRequired[HttpEndpointDestinationUpdateDict]
    amazon_open_search_serverless_destination_update: NotRequired[AmazonOpenSearchServerlessDestinationUpdateDict]
    snowflake_destination_update: NotRequired[SnowflakeDestinationUpdateDict]
    iceberg_destination_update: NotRequired[IcebergDestinationUpdateDict]
