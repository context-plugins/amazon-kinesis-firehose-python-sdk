from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDeliveryStream(str, Enum):
    FIREHOSE_20150804_DELETE_DELIVERY_STREAM = "Firehose_20150804.DeleteDeliveryStream"

    __str__ = str.__str__


XAmzTargetDeleteDeliveryStreamOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDeliveryStream | str, open_enum_validator(XAmzTargetDeleteDeliveryStream)
]
