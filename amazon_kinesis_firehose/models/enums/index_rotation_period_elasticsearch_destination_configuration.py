from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IndexRotationPeriodElasticsearchDestinationConfiguration(str, Enum):
    """The Elasticsearch index rotation period. Index rotation appends a timestamp to the IndexName to facilitate the
    expiration of old data. For more information, see Index Rotation for the Amazon OpenSearch Service Destination. The
    default value is OneDay."""

    NO_ROTATION = "NoRotation"
    ONE_HOUR = "OneHour"
    ONE_DAY = "OneDay"
    ONE_WEEK = "OneWeek"
    ONE_MONTH = "OneMonth"

    __str__ = str.__str__


IndexRotationPeriodElasticsearchDestinationConfigurationOrStr: TypeAlias = Annotated[
    IndexRotationPeriodElasticsearchDestinationConfiguration | str,
    open_enum_validator(IndexRotationPeriodElasticsearchDestinationConfiguration),
]
