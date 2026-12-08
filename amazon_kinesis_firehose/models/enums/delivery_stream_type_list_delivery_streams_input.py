from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeliveryStreamTypeListDeliveryStreamsInput(str, Enum):
    """The Firehose stream type. This can be one of the following values: DirectPut: Provider applications access the
    Firehose stream directly. KinesisStreamAsSource: The Firehose stream uses a Kinesis data stream as a source. This
    parameter is optional. If this parameter is omitted, Firehose streams of all types are returned."""

    DIRECT_PUT = "DirectPut"
    KINESIS_STREAM_AS_SOURCE = "KinesisStreamAsSource"
    MSKAS_SOURCE = "MSKAsSource"
    DATABASE_AS_SOURCE = "DatabaseAsSource"

    __str__ = str.__str__


DeliveryStreamTypeListDeliveryStreamsInputOrStr: TypeAlias = Annotated[
    DeliveryStreamTypeListDeliveryStreamsInput | str, open_enum_validator(DeliveryStreamTypeListDeliveryStreamsInput)
]
