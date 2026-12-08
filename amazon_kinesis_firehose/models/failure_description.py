from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_failure_description import TypeFailureDescriptionOrStr


class FailureDescription(SdkBaseModel):
    type_: TypeFailureDescriptionOrStr = Field(alias="Type")
    """The type of error that caused the failure."""

    details: str = Field(alias="Details")
    """A message providing details about the error that caused the failure."""


class FailureDescriptionDict(TypedDict):
    type_: TypeFailureDescriptionOrStr
    details: str
