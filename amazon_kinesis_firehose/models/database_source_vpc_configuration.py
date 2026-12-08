from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DatabaseSourceVpcConfiguration(SdkBaseModel):
    vpc_endpoint_service_name: str = Field(alias="VpcEndpointServiceName")
    """The VPC endpoint service name which Firehose uses to create a PrivateLink to the database. The endpoint service
    must have the Firehose service principle firehose.amazonaws.com as an allowed principal on the VPC endpoint service.
    The VPC endpoint service name is a string that looks like com.amazonaws.vpce... Amazon Data Firehose is in preview
    release and is subject to change."""


class DatabaseSourceVpcConfigurationDict(TypedDict):
    vpc_endpoint_service_name: str
