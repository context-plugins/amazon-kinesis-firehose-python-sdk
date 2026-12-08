from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TableCreationConfiguration(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Specify whether you want to enable automatic table creation. Amazon Data Firehose is in preview release and is
    subject to change."""


class TableCreationConfigurationDict(TypedDict):
    enabled: bool
