from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KmsEncryptionConfig(SdkBaseModel):
    awskms_key_arn: str = Field(alias="AWSKMSKeyARN")
    """The Amazon Resource Name (ARN) of the encryption key. Must belong to the same Amazon Web Services Region as the
    destination Amazon S3 bucket. For more information, see Amazon Resource Names (ARNs) and Amazon Web Services Service
    Namespaces."""


class KmsEncryptionConfigDict(TypedDict):
    awskms_key_arn: str
