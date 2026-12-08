from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.no_encryption_config import NoEncryptionConfigOrStr
from .kms_encryption_config import KmsEncryptionConfig, KmsEncryptionConfigDict


class EncryptionConfiguration(SdkBaseModel):
    no_encryption_config: Optional[NoEncryptionConfigOrStr] = Field(default=UNSET, alias="NoEncryptionConfig")
    """Specifically override existing encryption information to ensure that no encryption is used."""

    kms_encryption_config: Optional[KmsEncryptionConfig] = Field(default=UNSET, alias="KMSEncryptionConfig")


class EncryptionConfigurationDict(TypedDict):
    no_encryption_config: NotRequired[NoEncryptionConfigOrStr]
    kms_encryption_config: NotRequired[KmsEncryptionConfigDict]
