from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .serializer import Serializer, SerializerDict


class OutputFormatConfiguration(SdkBaseModel):
    serializer: Optional[Serializer] = Field(default=UNSET, alias="Serializer")


class OutputFormatConfigurationDict(TypedDict):
    serializer: NotRequired[SerializerDict]
