from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IndexRotationPeriodElasticsearchDestinationUpdate(str, Enum):
    """The Elasticsearch index rotation period. Index rotation appends a timestamp to IndexName to facilitate the
    expiration of old data. For more information, see Index Rotation for the Amazon OpenSearch Service Destination.
    Default value is OneDay."""

    NO_ROTATION = "NoRotation"
    ONE_HOUR = "OneHour"
    ONE_DAY = "OneDay"
    ONE_WEEK = "OneWeek"
    ONE_MONTH = "OneMonth"

    __str__ = str.__str__


IndexRotationPeriodElasticsearchDestinationUpdateOrStr: TypeAlias = Annotated[
    IndexRotationPeriodElasticsearchDestinationUpdate | str,
    open_enum_validator(IndexRotationPeriodElasticsearchDestinationUpdate),
]
