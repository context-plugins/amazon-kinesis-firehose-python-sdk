from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.default_document_id_format import DefaultDocumentIdFormatOrStr


class DocumentIdOptions(SdkBaseModel):
    default_document_id_format: DefaultDocumentIdFormatOrStr = Field(alias="DefaultDocumentIdFormat")
    """When the FIREHOSE_DEFAULT option is chosen, Firehose generates a unique document ID for each record based on a
    unique internal identifier. The generated document ID is stable across multiple delivery attempts, which helps
    prevent the same record from being indexed multiple times with different document IDs. When the NO_DOCUMENT_ID
    option is chosen, Firehose does not include any document IDs in the requests it sends to the Amazon OpenSearch
    Service. This causes the Amazon OpenSearch Service domain to generate document IDs. In case of multiple delivery
    attempts, this may cause the same record to"""


class DocumentIdOptionsDict(TypedDict):
    default_document_id_format: DefaultDocumentIdFormatOrStr
