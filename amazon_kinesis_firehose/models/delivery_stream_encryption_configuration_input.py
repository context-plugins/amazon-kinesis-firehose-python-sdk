from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_type import KeyTypeOrStr


class DeliveryStreamEncryptionConfigurationInput(SdkBaseModel):
    key_arn: Optional[str] = Field(default=UNSET, alias="KeyARN")
    """If you set KeyType to CUSTOMER_MANAGED_CMK, you must specify the Amazon Resource Name (ARN) of the CMK. If you
    set KeyType to Amazon Web Services_OWNED_CMK, Firehose uses a service-account CMK."""

    key_type: KeyTypeOrStr = Field(alias="KeyType")
    """Indicates the type of customer master key (CMK) to use for encryption. The default setting is Amazon Web
    Services_OWNED_CMK. For more information about CMKs, see Customer Master Keys (CMKs). When you invoke
    CreateDeliveryStream or StartDeliveryStreamEncryption with KeyType set to CUSTOMER_MANAGED_CMK, Firehose invokes the
    Amazon KMS operation CreateGrant to create a grant that allows the Firehose service to use the customer managed CMK
    to perform encryption and decryption. Firehose manages that grant. When you invoke StartDeliveryStreamEncryption to
    change the CMK for a Firehose stream that is"""


class DeliveryStreamEncryptionConfigurationInputDict(TypedDict):
    key_arn: NotRequired[str]
    key_type: KeyTypeOrStr
