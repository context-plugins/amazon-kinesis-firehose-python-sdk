from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeliveryStreamEncryptionConfiguration(str, Enum):
    """This is the server-side encryption (SSE) status for the Firehose stream. For a full description of the different
    values of this status, see StartDeliveryStreamEncryption and StopDeliveryStreamEncryption. If this status is
    ENABLING_FAILED or DISABLING_FAILED, it is the status of the most recent attempt to enable or disable SSE,
    respectively."""

    ENABLED = "ENABLED"
    ENABLING = "ENABLING"
    ENABLING_FAILED = "ENABLING_FAILED"
    DISABLED = "DISABLED"
    DISABLING = "DISABLING"
    DISABLING_FAILED = "DISABLING_FAILED"

    __str__ = str.__str__


StatusDeliveryStreamEncryptionConfigurationOrStr: TypeAlias = Annotated[
    StatusDeliveryStreamEncryptionConfiguration | str, open_enum_validator(StatusDeliveryStreamEncryptionConfiguration)
]
