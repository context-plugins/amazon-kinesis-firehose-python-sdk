from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .amazon_open_search_serverless_destination_configuration import (
    AmazonOpenSearchServerlessDestinationConfiguration,
    AmazonOpenSearchServerlessDestinationConfigurationDict,
)
from .amazonopensearchservice_destination_configuration import (
    AmazonopensearchserviceDestinationConfiguration,
    AmazonopensearchserviceDestinationConfigurationDict,
)
from .database_source_configuration import DatabaseSourceConfiguration, DatabaseSourceConfigurationDict
from .delivery_stream_encryption_configuration_input import (
    DeliveryStreamEncryptionConfigurationInput,
    DeliveryStreamEncryptionConfigurationInputDict,
)
from .direct_put_source_configuration import DirectPutSourceConfiguration, DirectPutSourceConfigurationDict
from .elasticsearch_destination_configuration import (
    ElasticsearchDestinationConfiguration,
    ElasticsearchDestinationConfigurationDict,
)
from .enums.delivery_stream_type import DeliveryStreamTypeOrStr
from .extended_s3_destination_configuration import (
    ExtendedS3DestinationConfiguration,
    ExtendedS3DestinationConfigurationDict,
)
from .http_endpoint_destination_configuration import (
    HttpEndpointDestinationConfiguration,
    HttpEndpointDestinationConfigurationDict,
)
from .iceberg_destination_configuration import IcebergDestinationConfiguration, IcebergDestinationConfigurationDict
from .kinesis_stream_source_configuration import KinesisStreamSourceConfiguration, KinesisStreamSourceConfigurationDict
from .msk_source_configuration import MskSourceConfiguration, MskSourceConfigurationDict
from .redshift_destination_configuration import RedshiftDestinationConfiguration, RedshiftDestinationConfigurationDict
from .s3_destination_configuration import S3DestinationConfiguration, S3DestinationConfigurationDict
from .snowflake_destination_configuration import (
    SnowflakeDestinationConfiguration,
    SnowflakeDestinationConfigurationDict,
)
from .splunk_destination_configuration import SplunkDestinationConfiguration, SplunkDestinationConfigurationDict
from .tag_model import TagModel, TagModelDict


class CreateDeliveryStreamInput(SdkBaseModel):
    delivery_stream_name: str = Field(alias="DeliveryStreamName")
    """The name of the Firehose stream. This name must be unique per Amazon Web Services account in the same Amazon Web
    Services Region. If the Firehose streams are in different accounts or different Regions, you can have multiple
    Firehose streams with the same name."""

    delivery_stream_type: Optional[DeliveryStreamTypeOrStr] = Field(default=UNSET, alias="DeliveryStreamType")
    """The Firehose stream type. This parameter can be one of the following values: DirectPut: Provider applications
    access the Firehose stream directly. KinesisStreamAsSource: The Firehose stream uses a Kinesis data stream as a
    source."""

    direct_put_source_configuration: Optional[DirectPutSourceConfiguration] = Field(
        default=UNSET, alias="DirectPutSourceConfiguration"
    )
    kinesis_stream_source_configuration: Optional[KinesisStreamSourceConfiguration] = Field(
        default=UNSET, alias="KinesisStreamSourceConfiguration"
    )
    delivery_stream_encryption_configuration_input: Optional[DeliveryStreamEncryptionConfigurationInput] = Field(
        default=UNSET, alias="DeliveryStreamEncryptionConfigurationInput"
    )
    s3_destination_configuration: Optional[S3DestinationConfiguration] = Field(
        default=UNSET, alias="S3DestinationConfiguration"
    )
    extended_s3_destination_configuration: Optional[ExtendedS3DestinationConfiguration] = Field(
        default=UNSET, alias="ExtendedS3DestinationConfiguration"
    )
    redshift_destination_configuration: Optional[RedshiftDestinationConfiguration] = Field(
        default=UNSET, alias="RedshiftDestinationConfiguration"
    )
    elasticsearch_destination_configuration: Optional[ElasticsearchDestinationConfiguration] = Field(
        default=UNSET, alias="ElasticsearchDestinationConfiguration"
    )
    amazonopensearchservice_destination_configuration: Optional[
        AmazonopensearchserviceDestinationConfiguration
    ] = Field(default=UNSET, alias="AmazonopensearchserviceDestinationConfiguration")
    splunk_destination_configuration: Optional[SplunkDestinationConfiguration] = Field(
        default=UNSET, alias="SplunkDestinationConfiguration"
    )
    http_endpoint_destination_configuration: Optional[HttpEndpointDestinationConfiguration] = Field(
        default=UNSET, alias="HttpEndpointDestinationConfiguration"
    )
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A set of tags to assign to the Firehose stream. A tag is a key-value pair that you can define and assign to
    Amazon Web Services resources. Tags are metadata. For example, you can add friendly names and descriptions or other
    types of information that can help you distinguish the Firehose stream. For more information about tags, see Using
    Cost Allocation Tags in the Amazon Web Services Billing and Cost Management User Guide. You can specify up to 50
    tags when creating a Firehose stream. If you specify tags in the CreateDeliveryStream action, Amazon Data Firehose
    performs an additional authorizat"""

    amazon_open_search_serverless_destination_configuration: Optional[
        AmazonOpenSearchServerlessDestinationConfiguration
    ] = Field(default=UNSET, alias="AmazonOpenSearchServerlessDestinationConfiguration")
    msk_source_configuration: Optional[MskSourceConfiguration] = Field(default=UNSET, alias="MSKSourceConfiguration")
    snowflake_destination_configuration: Optional[SnowflakeDestinationConfiguration] = Field(
        default=UNSET, alias="SnowflakeDestinationConfiguration"
    )
    iceberg_destination_configuration: Optional[IcebergDestinationConfiguration] = Field(
        default=UNSET, alias="IcebergDestinationConfiguration"
    )
    database_source_configuration: Optional[DatabaseSourceConfiguration] = Field(
        default=UNSET, alias="DatabaseSourceConfiguration"
    )


class CreateDeliveryStreamInputDict(TypedDict):
    delivery_stream_name: str
    delivery_stream_type: NotRequired[DeliveryStreamTypeOrStr]
    direct_put_source_configuration: NotRequired[DirectPutSourceConfigurationDict]
    kinesis_stream_source_configuration: NotRequired[KinesisStreamSourceConfigurationDict]
    delivery_stream_encryption_configuration_input: NotRequired[DeliveryStreamEncryptionConfigurationInputDict]
    s3_destination_configuration: NotRequired[S3DestinationConfigurationDict]
    extended_s3_destination_configuration: NotRequired[ExtendedS3DestinationConfigurationDict]
    redshift_destination_configuration: NotRequired[RedshiftDestinationConfigurationDict]
    elasticsearch_destination_configuration: NotRequired[ElasticsearchDestinationConfigurationDict]
    amazonopensearchservice_destination_configuration: NotRequired[AmazonopensearchserviceDestinationConfigurationDict]
    splunk_destination_configuration: NotRequired[SplunkDestinationConfigurationDict]
    http_endpoint_destination_configuration: NotRequired[HttpEndpointDestinationConfigurationDict]
    tags: NotRequired[list[TagModelDict]]
    amazon_open_search_serverless_destination_configuration: NotRequired[
        AmazonOpenSearchServerlessDestinationConfigurationDict
    ]
    msk_source_configuration: NotRequired[MskSourceConfigurationDict]
    snowflake_destination_configuration: NotRequired[SnowflakeDestinationConfigurationDict]
    iceberg_destination_configuration: NotRequired[IcebergDestinationConfigurationDict]
    database_source_configuration: NotRequired[DatabaseSourceConfigurationDict]
