from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IndexRotationPeriod(str, Enum):
    """The Amazon OpenSearch Service index rotation period. Index rotation appends a timestamp to the IndexName to
    facilitate the expiration of old data."""

    NO_ROTATION = "NoRotation"
    ONE_HOUR = "OneHour"
    ONE_DAY = "OneDay"
    ONE_WEEK = "OneWeek"
    ONE_MONTH = "OneMonth"

    __str__ = str.__str__


IndexRotationPeriodOrStr: TypeAlias = Annotated[IndexRotationPeriod | str, open_enum_validator(IndexRotationPeriod)]
