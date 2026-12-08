from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopDeliveryStreamEncryption(str, Enum):
    FIREHOSE_20150804_STOP_DELIVERY_STREAM_ENCRYPTION = "Firehose_20150804.StopDeliveryStreamEncryption"

    __str__ = str.__str__


XAmzTargetStopDeliveryStreamEncryptionOrStr: TypeAlias = Annotated[
    XAmzTargetStopDeliveryStreamEncryption | str, open_enum_validator(XAmzTargetStopDeliveryStreamEncryption)
]
