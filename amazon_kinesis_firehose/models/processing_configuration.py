from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .processor import Processor, ProcessorDict


class ProcessingConfiguration(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Enables or disables data processing."""

    processors: Optional[list[Processor]] = Field(default=UNSET, alias="Processors")
    """The data processors."""


class ProcessingConfigurationDict(TypedDict):
    enabled: NotRequired[bool]
    processors: NotRequired[list[ProcessorDict]]
