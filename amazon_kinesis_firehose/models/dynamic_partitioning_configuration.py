from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retry_options_model import RetryOptionsModel, RetryOptionsModelDict


class DynamicPartitioningConfiguration(SdkBaseModel):
    retry_options: Optional[RetryOptionsModel] = Field(default=UNSET, alias="RetryOptions")
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Specifies that the dynamic partitioning is enabled for this Firehose stream."""


class DynamicPartitioningConfigurationDict(TypedDict):
    retry_options: NotRequired[RetryOptionsModelDict]
    enabled: NotRequired[bool]
