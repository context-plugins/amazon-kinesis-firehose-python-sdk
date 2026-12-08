from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HttpEndpointCommonAttribute(SdkBaseModel):
    attribute_name: str = Field(alias="AttributeName")
    """The name of the HTTP endpoint common attribute."""

    attribute_value: str = Field(alias="AttributeValue")
    """The value of the HTTP endpoint common attribute."""


class HttpEndpointCommonAttributeDict(TypedDict):
    attribute_name: str
    attribute_value: str
