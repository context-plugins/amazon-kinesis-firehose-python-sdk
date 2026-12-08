from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hive_json_ser_de import HiveJsonSerDe, HiveJsonSerDeDict
from .open_x_json_ser_de import OpenXJsonSerDe, OpenXJsonSerDeDict


class Deserializer(SdkBaseModel):
    open_x_json_ser_de: Optional[OpenXJsonSerDe] = Field(default=UNSET, alias="OpenXJsonSerDe")
    hive_json_ser_de: Optional[HiveJsonSerDe] = Field(default=UNSET, alias="HiveJsonSerDe")


class DeserializerDict(TypedDict):
    open_x_json_ser_de: NotRequired[OpenXJsonSerDeDict]
    hive_json_ser_de: NotRequired[HiveJsonSerDeDict]
