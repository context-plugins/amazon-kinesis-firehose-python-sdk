from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DatabaseColumnList(SdkBaseModel):
    include: Optional[list[str]] = Field(default=UNSET, alias="Include")
    """The list of column patterns in source database to be included for Firehose to read from. Amazon Data Firehose is
    in preview release and is subject to change."""

    exclude: Optional[list[str]] = Field(default=UNSET, alias="Exclude")
    """The list of column patterns in source database to be excluded for Firehose to read from. Amazon Data Firehose is
    in preview release and is subject to change."""


class DatabaseColumnListDict(TypedDict):
    include: NotRequired[list[str]]
    exclude: NotRequired[list[str]]
