from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IndexRotationPeriodAmazonopensearchserviceDestinationUpdate(str, Enum):
    """The Amazon OpenSearch Service index rotation period. Index rotation appends a timestamp to IndexName to
    facilitate the expiration of old data."""

    NO_ROTATION = "NoRotation"
    ONE_HOUR = "OneHour"
    ONE_DAY = "OneDay"
    ONE_WEEK = "OneWeek"
    ONE_MONTH = "OneMonth"

    __str__ = str.__str__


IndexRotationPeriodAmazonopensearchserviceDestinationUpdateOrStr: TypeAlias = Annotated[
    IndexRotationPeriodAmazonopensearchserviceDestinationUpdate | str,
    open_enum_validator(IndexRotationPeriodAmazonopensearchserviceDestinationUpdate),
]
