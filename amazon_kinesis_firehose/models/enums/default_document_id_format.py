from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultDocumentIdFormat(str, Enum):
    """When the FIREHOSE_DEFAULT option is chosen, Firehose generates a unique document ID for each record based on a
    unique internal identifier. The generated document ID is stable across multiple delivery attempts, which helps
    prevent the same record from being indexed multiple times with different document IDs. When the NO_DOCUMENT_ID
    option is chosen, Firehose does not include any document IDs in the requests it sends to the Amazon OpenSearch
    Service. This causes the Amazon OpenSearch Service domain to generate document IDs. In case of multiple delivery
    attempts, this may cause the same record to"""

    FIREHOSE_DEFAULT = "FIREHOSE_DEFAULT"
    NO_DOCUMENT_ID = "NO_DOCUMENT_ID"

    __str__ = str.__str__


DefaultDocumentIdFormatOrStr: TypeAlias = Annotated[
    DefaultDocumentIdFormat | str, open_enum_validator(DefaultDocumentIdFormat)
]
