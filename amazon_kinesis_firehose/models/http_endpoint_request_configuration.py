from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.content_encoding import ContentEncodingOrStr
from .http_endpoint_common_attribute import HttpEndpointCommonAttribute, HttpEndpointCommonAttributeDict


class HttpEndpointRequestConfiguration(SdkBaseModel):
    content_encoding: Optional[ContentEncodingOrStr] = Field(default=UNSET, alias="ContentEncoding")
    """Firehose uses the content encoding to compress the body of a request before sending the request to the
    destination. For more information, see Content-Encoding in MDN Web Docs, the official Mozilla documentation."""

    common_attributes: Optional[list[HttpEndpointCommonAttribute]] = Field(default=UNSET, alias="CommonAttributes")
    """Describes the metadata sent to the HTTP endpoint destination."""


class HttpEndpointRequestConfigurationDict(TypedDict):
    content_encoding: NotRequired[ContentEncodingOrStr]
    common_attributes: NotRequired[list[HttpEndpointCommonAttributeDict]]
