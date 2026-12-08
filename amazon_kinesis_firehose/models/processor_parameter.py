from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.parameter_name import ParameterNameOrStr


class ProcessorParameter(SdkBaseModel):
    parameter_name: ParameterNameOrStr = Field(alias="ParameterName")
    """The name of the parameter. Currently the following default values are supported: 3 for NumberOfRetries and 60 for
    the BufferIntervalInSeconds. The BufferSizeInMBs ranges between 0.2 MB and up to 3MB. The default buffering hint is
    1MB for all destinations, except Splunk. For Splunk, the default buffering hint is 256 KB."""

    parameter_value: str = Field(alias="ParameterValue")
    """The parameter value."""


class ProcessorParameterDict(TypedDict):
    parameter_name: ParameterNameOrStr
    parameter_value: str
