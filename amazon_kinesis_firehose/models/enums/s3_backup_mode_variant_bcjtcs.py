from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3BackupModeVariantBcjtcs(str, Enum):
    """The Amazon S3 backup mode."""

    FAILED_DOCUMENTS_ONLY = "FailedDocumentsOnly"
    ALL_DOCUMENTS = "AllDocuments"

    __str__ = str.__str__


S3BackupModeVariantBcjtcsOrStr: TypeAlias = Annotated[
    S3BackupModeVariantBcjtcs | str, open_enum_validator(S3BackupModeVariantBcjtcs)
]
