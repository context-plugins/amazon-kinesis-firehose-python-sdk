from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Record(SdkBaseModel):
    data: str = Field(alias="Data")
    """The data blob, which is base64-encoded when the blob is serialized. The maximum size of the data blob, before
    base64-encoding, is 1,000 KiB."""


class RecordDict(TypedDict):
    data: str
