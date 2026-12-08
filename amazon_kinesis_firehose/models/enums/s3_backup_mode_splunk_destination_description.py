from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3BackupModeSplunkDestinationDescription(str, Enum):
    """Defines how documents should be delivered to Amazon S3. When set to FailedDocumentsOnly, Firehose writes any data
    that could not be indexed to the configured Amazon S3 destination. When set to AllDocuments, Firehose delivers all
    incoming records to Amazon S3, and also writes failed documents to Amazon S3. Default value is
    FailedDocumentsOnly."""

    FAILED_EVENTS_ONLY = "FailedEventsOnly"
    ALL_EVENTS = "AllEvents"

    __str__ = str.__str__


S3BackupModeSplunkDestinationDescriptionOrStr: TypeAlias = Annotated[
    S3BackupModeSplunkDestinationDescription | str, open_enum_validator(S3BackupModeSplunkDestinationDescription)
]
