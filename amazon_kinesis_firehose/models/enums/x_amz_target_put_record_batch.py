from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutRecordBatch(str, Enum):
    FIREHOSE_20150804_PUT_RECORD_BATCH = "Firehose_20150804.PutRecordBatch"

    __str__ = str.__str__


XAmzTargetPutRecordBatchOrStr: TypeAlias = Annotated[
    XAmzTargetPutRecordBatch | str, open_enum_validator(XAmzTargetPutRecordBatch)
]
