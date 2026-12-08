from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTagDeliveryStream(str, Enum):
    FIREHOSE_20150804_TAG_DELIVERY_STREAM = "Firehose_20150804.TagDeliveryStream"

    __str__ = str.__str__


XAmzTargetTagDeliveryStreamOrStr: TypeAlias = Annotated[
    XAmzTargetTagDeliveryStream | str, open_enum_validator(XAmzTargetTagDeliveryStream)
]
