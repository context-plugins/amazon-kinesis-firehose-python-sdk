from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonKinesisFirehoseOperationsApi(str, Enum):
    FIREHOSE_20150804_LIST_TAGS_FOR_DELIVERY_STREAM = "Firehose_20150804.ListTagsForDeliveryStream"

    __str__ = str.__str__


XAmzTargetAmazonKinesisFirehoseOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonKinesisFirehoseOperationsApi | str,
    open_enum_validator(XAmzTargetAmazonKinesisFirehoseOperationsApi),
]
