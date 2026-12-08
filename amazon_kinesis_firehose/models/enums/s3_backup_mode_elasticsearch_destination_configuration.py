from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3BackupModeElasticsearchDestinationConfiguration(str, Enum):
    """Defines how documents should be delivered to Amazon S3. When it is set to FailedDocumentsOnly, Firehose writes
    any documents that could not be indexed to the configured Amazon S3 destination, with
    AmazonOpenSearchService-failed/ appended to the key prefix. When set to AllDocuments, Firehose delivers all incoming
    records to Amazon S3, and also writes failed documents with AmazonOpenSearchService-failed/ appended to the prefix.
    For more information, see Amazon S3 Backup for the Amazon OpenSearch Service Destination. Default value is
    FailedDocumentsOnly. You can't change this backup mode after yo"""

    FAILED_DOCUMENTS_ONLY = "FailedDocumentsOnly"
    ALL_DOCUMENTS = "AllDocuments"

    __str__ = str.__str__


S3BackupModeElasticsearchDestinationConfigurationOrStr: TypeAlias = Annotated[
    S3BackupModeElasticsearchDestinationConfiguration | str,
    open_enum_validator(S3BackupModeElasticsearchDestinationConfiguration),
]
