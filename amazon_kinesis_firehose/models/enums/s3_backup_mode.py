from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3BackupMode(str, Enum):
    """Defines how documents should be delivered to Amazon S3. When it is set to FailedDocumentsOnly, Firehose writes
    any documents that could not be indexed to the configured Amazon S3 destination, with
    AmazonOpenSearchService-failed/ appended to the key prefix. When set to AllDocuments, Firehose delivers all incoming
    records to Amazon S3, and also writes failed documents with AmazonOpenSearchService-failed/ appended to the
    prefix."""

    FAILED_DOCUMENTS_ONLY = "FailedDocumentsOnly"
    ALL_DOCUMENTS = "AllDocuments"

    __str__ = str.__str__


S3BackupModeOrStr: TypeAlias = Annotated[S3BackupMode | str, open_enum_validator(S3BackupMode)]
