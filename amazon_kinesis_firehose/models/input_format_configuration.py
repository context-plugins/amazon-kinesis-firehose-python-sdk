from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deserializer import Deserializer, DeserializerDict


class InputFormatConfiguration(SdkBaseModel):
    deserializer: Optional[Deserializer] = Field(default=UNSET, alias="Deserializer")


class InputFormatConfigurationDict(TypedDict):
    deserializer: NotRequired[DeserializerDict]
