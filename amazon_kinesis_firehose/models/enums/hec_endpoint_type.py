from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HecEndpointType(str, Enum):
    """This type can be either "Raw" or "Event."
    """

    RAW = "Raw"
    EVENT = "Event"

    __str__ = str.__str__


HecEndpointTypeOrStr: TypeAlias = Annotated[HecEndpointType | str, open_enum_validator(HecEndpointType)]
