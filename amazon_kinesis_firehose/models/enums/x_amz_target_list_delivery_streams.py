from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDeliveryStreams(str, Enum):
    FIREHOSE_20150804_LIST_DELIVERY_STREAMS = "Firehose_20150804.ListDeliveryStreams"

    __str__ = str.__str__


XAmzTargetListDeliveryStreamsOrStr: TypeAlias = Annotated[
    XAmzTargetListDeliveryStreams | str, open_enum_validator(XAmzTargetListDeliveryStreams)
]
