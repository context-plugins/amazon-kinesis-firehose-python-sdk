from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutRecord(str, Enum):
    FIREHOSE_20150804_PUT_RECORD = "Firehose_20150804.PutRecord"

    __str__ = str.__str__


XAmzTargetPutRecordOrStr: TypeAlias = Annotated[XAmzTargetPutRecord | str, open_enum_validator(XAmzTargetPutRecord)]
