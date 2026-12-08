from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr
from .processor_parameter import ProcessorParameter, ProcessorParameterDict


class Processor(SdkBaseModel):
    type_: TypeOrStr = Field(alias="Type")
    """The type of processor."""

    parameters: Optional[list[ProcessorParameter]] = Field(default=UNSET, alias="Parameters")
    """The processor parameters."""


class ProcessorDict(TypedDict):
    type_: TypeOrStr
    parameters: NotRequired[list[ProcessorParameterDict]]
