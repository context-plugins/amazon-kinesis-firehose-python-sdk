from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUntagDeliveryStream(str, Enum):
    FIREHOSE_20150804_UNTAG_DELIVERY_STREAM = "Firehose_20150804.UntagDeliveryStream"

    __str__ = str.__str__


XAmzTargetUntagDeliveryStreamOrStr: TypeAlias = Annotated[
    XAmzTargetUntagDeliveryStream | str, open_enum_validator(XAmzTargetUntagDeliveryStream)
]
