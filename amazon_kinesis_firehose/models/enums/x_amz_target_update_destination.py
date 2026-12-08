from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDestination(str, Enum):
    FIREHOSE_20150804_UPDATE_DESTINATION = "Firehose_20150804.UpdateDestination"

    __str__ = str.__str__


XAmzTargetUpdateDestinationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDestination | str, open_enum_validator(XAmzTargetUpdateDestination)
]
