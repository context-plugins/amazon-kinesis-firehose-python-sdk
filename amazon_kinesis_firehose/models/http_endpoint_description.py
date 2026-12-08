from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HttpEndpointDescription(SdkBaseModel):
    url: Optional[str] = Field(default=UNSET, alias="Url")
    """The URL of the HTTP endpoint selected as the destination."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the HTTP endpoint selected as the destination."""


class HttpEndpointDescriptionDict(TypedDict):
    url: NotRequired[str]
    name: NotRequired[str]
