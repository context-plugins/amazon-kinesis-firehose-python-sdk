from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeliveryStreamStatus(str, Enum):
    """The status of the Firehose stream. If the status of a Firehose stream is CREATING_FAILED, this status doesn't
    change, and you can't invoke CreateDeliveryStream again on it. However, you can invoke the DeleteDeliveryStream
    operation to delete it."""

    CREATING = "CREATING"
    CREATING_FAILED = "CREATING_FAILED"
    DELETING = "DELETING"
    DELETING_FAILED = "DELETING_FAILED"
    ACTIVE = "ACTIVE"

    __str__ = str.__str__


DeliveryStreamStatusOrStr: TypeAlias = Annotated[DeliveryStreamStatus | str, open_enum_validator(DeliveryStreamStatus)]
