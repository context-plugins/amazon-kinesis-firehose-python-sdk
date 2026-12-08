from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .orc_ser_de import OrcSerDe, OrcSerDeDict
from .parquet_ser_de import ParquetSerDe, ParquetSerDeDict


class Serializer(SdkBaseModel):
    parquet_ser_de: Optional[ParquetSerDe] = Field(default=UNSET, alias="ParquetSerDe")
    orc_ser_de: Optional[OrcSerDe] = Field(default=UNSET, alias="OrcSerDe")


class SerializerDict(TypedDict):
    parquet_ser_de: NotRequired[ParquetSerDeDict]
    orc_ser_de: NotRequired[OrcSerDeDict]
