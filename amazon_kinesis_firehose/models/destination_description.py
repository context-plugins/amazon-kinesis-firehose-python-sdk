from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .amazon_open_search_serverless_destination_description import (
    AmazonOpenSearchServerlessDestinationDescription,
    AmazonOpenSearchServerlessDestinationDescriptionDict,
)
from .amazonopensearchservice_destination_description import (
    AmazonopensearchserviceDestinationDescription,
    AmazonopensearchserviceDestinationDescriptionDict,
)
from .elasticsearch_destination_description import (
    ElasticsearchDestinationDescription,
    ElasticsearchDestinationDescriptionDict,
)
from .extended_s3_destination_description import ExtendedS3DestinationDescription, ExtendedS3DestinationDescriptionDict
from .http_endpoint_destination_description import (
    HttpEndpointDestinationDescription,
    HttpEndpointDestinationDescriptionDict,
)
from .iceberg_destination_description import IcebergDestinationDescription, IcebergDestinationDescriptionDict
from .redshift_destination_description import RedshiftDestinationDescription, RedshiftDestinationDescriptionDict
from .s3_destination_description import S3DestinationDescription, S3DestinationDescriptionDict
from .snowflake_destination_description import SnowflakeDestinationDescription, SnowflakeDestinationDescriptionDict
from .splunk_destination_description import SplunkDestinationDescription, SplunkDestinationDescriptionDict


class DestinationDescription(SdkBaseModel):
    destination_id: str = Field(alias="DestinationId")
    """The ID of the destination."""

    s3_destination_description: Optional[S3DestinationDescription] = Field(
        default=UNSET, alias="S3DestinationDescription"
    )
    extended_s3_destination_description: Optional[ExtendedS3DestinationDescription] = Field(
        default=UNSET, alias="ExtendedS3DestinationDescription"
    )
    redshift_destination_description: Optional[RedshiftDestinationDescription] = Field(
        default=UNSET, alias="RedshiftDestinationDescription"
    )
    elasticsearch_destination_description: Optional[ElasticsearchDestinationDescription] = Field(
        default=UNSET, alias="ElasticsearchDestinationDescription"
    )
    amazonopensearchservice_destination_description: Optional[AmazonopensearchserviceDestinationDescription] = Field(
        default=UNSET, alias="AmazonopensearchserviceDestinationDescription"
    )
    splunk_destination_description: Optional[SplunkDestinationDescription] = Field(
        default=UNSET, alias="SplunkDestinationDescription"
    )
    http_endpoint_destination_description: Optional[HttpEndpointDestinationDescription] = Field(
        default=UNSET, alias="HttpEndpointDestinationDescription"
    )
    snowflake_destination_description: Optional[SnowflakeDestinationDescription] = Field(
        default=UNSET, alias="SnowflakeDestinationDescription"
    )
    amazon_open_search_serverless_destination_description: Optional[
        AmazonOpenSearchServerlessDestinationDescription
    ] = Field(default=UNSET, alias="AmazonOpenSearchServerlessDestinationDescription")
    iceberg_destination_description: Optional[IcebergDestinationDescription] = Field(
        default=UNSET, alias="IcebergDestinationDescription"
    )


class DestinationDescriptionDict(TypedDict):
    destination_id: str
    s3_destination_description: NotRequired[S3DestinationDescriptionDict]
    extended_s3_destination_description: NotRequired[ExtendedS3DestinationDescriptionDict]
    redshift_destination_description: NotRequired[RedshiftDestinationDescriptionDict]
    elasticsearch_destination_description: NotRequired[ElasticsearchDestinationDescriptionDict]
    amazonopensearchservice_destination_description: NotRequired[AmazonopensearchserviceDestinationDescriptionDict]
    splunk_destination_description: NotRequired[SplunkDestinationDescriptionDict]
    http_endpoint_destination_description: NotRequired[HttpEndpointDestinationDescriptionDict]
    snowflake_destination_description: NotRequired[SnowflakeDestinationDescriptionDict]
    amazon_open_search_serverless_destination_description: NotRequired[
        AmazonOpenSearchServerlessDestinationDescriptionDict
    ]
    iceberg_destination_description: NotRequired[IcebergDestinationDescriptionDict]
