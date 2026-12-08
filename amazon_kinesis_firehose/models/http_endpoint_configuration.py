from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HttpEndpointConfiguration(SdkBaseModel):
    url: str = Field(alias="Url")
    """The URL of the HTTP endpoint selected as the destination. If you choose an HTTP endpoint as your destination,
    review and follow the instructions in the Appendix - HTTP Endpoint Delivery Request and Response Specifications."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the HTTP endpoint selected as the destination."""

    access_key: Optional[str] = Field(default=UNSET, alias="AccessKey")
    """The access key required for Kinesis Firehose to authenticate with the HTTP endpoint selected as the
    destination."""


class HttpEndpointConfigurationDict(TypedDict):
    url: str
    name: NotRequired[str]
    access_key: NotRequired[str]
