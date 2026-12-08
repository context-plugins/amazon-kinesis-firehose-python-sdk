from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDeliveryStream(str, Enum):
    FIREHOSE_20150804_DESCRIBE_DELIVERY_STREAM = "Firehose_20150804.DescribeDeliveryStream"

    __str__ = str.__str__


XAmzTargetDescribeDeliveryStreamOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDeliveryStream | str, open_enum_validator(XAmzTargetDescribeDeliveryStream)
]
