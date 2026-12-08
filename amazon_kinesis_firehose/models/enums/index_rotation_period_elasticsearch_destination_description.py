from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IndexRotationPeriodElasticsearchDestinationDescription(str, Enum):
    """The Elasticsearch index rotation period"""

    NO_ROTATION = "NoRotation"
    ONE_HOUR = "OneHour"
    ONE_DAY = "OneDay"
    ONE_WEEK = "OneWeek"
    ONE_MONTH = "OneMonth"

    __str__ = str.__str__


IndexRotationPeriodElasticsearchDestinationDescriptionOrStr: TypeAlias = Annotated[
    IndexRotationPeriodElasticsearchDestinationDescription | str,
    open_enum_validator(IndexRotationPeriodElasticsearchDestinationDescription),
]
