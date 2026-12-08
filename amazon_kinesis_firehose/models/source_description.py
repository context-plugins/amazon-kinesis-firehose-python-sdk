from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .database_source_description import DatabaseSourceDescription, DatabaseSourceDescriptionDict
from .direct_put_source_description import DirectPutSourceDescription, DirectPutSourceDescriptionDict
from .kinesis_stream_source_description import KinesisStreamSourceDescription, KinesisStreamSourceDescriptionDict
from .msk_source_description import MskSourceDescription, MskSourceDescriptionDict


class SourceDescription(SdkBaseModel):
    direct_put_source_description: Optional[DirectPutSourceDescription] = Field(
        default=UNSET, alias="DirectPutSourceDescription"
    )
    kinesis_stream_source_description: Optional[KinesisStreamSourceDescription] = Field(
        default=UNSET, alias="KinesisStreamSourceDescription"
    )
    msk_source_description: Optional[MskSourceDescription] = Field(default=UNSET, alias="MSKSourceDescription")
    database_source_description: Optional[DatabaseSourceDescription] = Field(
        default=UNSET, alias="DatabaseSourceDescription"
    )


class SourceDescriptionDict(TypedDict):
    direct_put_source_description: NotRequired[DirectPutSourceDescriptionDict]
    kinesis_stream_source_description: NotRequired[KinesisStreamSourceDescriptionDict]
    msk_source_description: NotRequired[MskSourceDescriptionDict]
    database_source_description: NotRequired[DatabaseSourceDescriptionDict]
