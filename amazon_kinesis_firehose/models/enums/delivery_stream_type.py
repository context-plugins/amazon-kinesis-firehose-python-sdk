from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeliveryStreamType(str, Enum):
    """The Firehose stream type. This parameter can be one of the following values: DirectPut: Provider applications
    access the Firehose stream directly. KinesisStreamAsSource: The Firehose stream uses a Kinesis data stream as a
    source."""

    DIRECT_PUT = "DirectPut"
    KINESIS_STREAM_AS_SOURCE = "KinesisStreamAsSource"
    MSKAS_SOURCE = "MSKAsSource"
    DATABASE_AS_SOURCE = "DatabaseAsSource"

    __str__ = str.__str__


DeliveryStreamTypeOrStr: TypeAlias = Annotated[DeliveryStreamType | str, open_enum_validator(DeliveryStreamType)]
