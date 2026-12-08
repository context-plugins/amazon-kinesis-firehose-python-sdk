from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartDeliveryStreamEncryption(str, Enum):
    FIREHOSE_20150804_START_DELIVERY_STREAM_ENCRYPTION = "Firehose_20150804.StartDeliveryStreamEncryption"

    __str__ = str.__str__


XAmzTargetStartDeliveryStreamEncryptionOrStr: TypeAlias = Annotated[
    XAmzTargetStartDeliveryStreamEncryption | str, open_enum_validator(XAmzTargetStartDeliveryStreamEncryption)
]
