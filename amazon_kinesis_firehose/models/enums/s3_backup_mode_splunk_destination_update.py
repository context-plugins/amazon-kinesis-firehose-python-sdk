from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3BackupModeSplunkDestinationUpdate(str, Enum):
    """Specifies how you want Firehose to back up documents to Amazon S3. When set to FailedDocumentsOnly, Firehose
    writes any data that could not be indexed to the configured Amazon S3 destination. When set to AllEvents, Firehose
    delivers all incoming records to Amazon S3, and also writes failed documents to Amazon S3. The default value is
    FailedEventsOnly. You can update this backup mode from FailedEventsOnly to AllEvents. You can't update it from
    AllEvents to FailedEventsOnly."""

    FAILED_EVENTS_ONLY = "FailedEventsOnly"
    ALL_EVENTS = "AllEvents"

    __str__ = str.__str__


S3BackupModeSplunkDestinationUpdateOrStr: TypeAlias = Annotated[
    S3BackupModeSplunkDestinationUpdate | str, open_enum_validator(S3BackupModeSplunkDestinationUpdate)
]
