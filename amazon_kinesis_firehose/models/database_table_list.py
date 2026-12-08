from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DatabaseTableList(SdkBaseModel):
    include: Optional[list[str]] = Field(default=UNSET, alias="Include")
    """The list of table patterns in source database endpoint to be included for Firehose to read from. Amazon Data
    Firehose is in preview release and is subject to change."""

    exclude: Optional[list[str]] = Field(default=UNSET, alias="Exclude")
    """The list of table patterns in source database endpoint to be excluded for Firehose to read from. Amazon Data
    Firehose is in preview release and is subject to change."""


class DatabaseTableListDict(TypedDict):
    include: NotRequired[list[str]]
    exclude: NotRequired[list[str]]
