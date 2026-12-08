from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConcurrentModificationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """A message that provides information about the error."""


class ConcurrentModificationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
