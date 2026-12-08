from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    """A unique identifier for the tag. Maximum length: 128 characters. Valid characters: Unicode letters, digits, white
    space, _ . / = + - % @"""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """An optional string, which you can use to describe or define the tag. Maximum length: 256 characters. Valid
    characters: Unicode letters, digits, white space, _ . / = + - % @"""


class TagModelDict(TypedDict):
    key: str
    value: NotRequired[str]
