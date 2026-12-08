from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_type_delivery_stream_encryption_configuration import KeyTypeDeliveryStreamEncryptionConfigurationOrStr
from .enums.status_delivery_stream_encryption_configuration import StatusDeliveryStreamEncryptionConfigurationOrStr
from .failure_description import FailureDescription, FailureDescriptionDict


class DeliveryStreamEncryptionConfiguration(SdkBaseModel):
    key_arn: Optional[str] = Field(default=UNSET, alias="KeyARN")
    """If KeyType is CUSTOMER_MANAGED_CMK, this field contains the ARN of the customer managed CMK. If KeyType is Amazon
    Web Services_OWNED_CMK, DeliveryStreamEncryptionConfiguration doesn't contain a value for KeyARN."""

    key_type: Optional[KeyTypeDeliveryStreamEncryptionConfigurationOrStr] = Field(default=UNSET, alias="KeyType")
    """Indicates the type of customer master key (CMK) that is used for encryption. The default setting is Amazon Web
    Services_OWNED_CMK. For more information about CMKs, see Customer Master Keys (CMKs)."""

    status: Optional[StatusDeliveryStreamEncryptionConfigurationOrStr] = Field(default=UNSET, alias="Status")
    """This is the server-side encryption (SSE) status for the Firehose stream. For a full description of the different
    values of this status, see StartDeliveryStreamEncryption and StopDeliveryStreamEncryption. If this status is
    ENABLING_FAILED or DISABLING_FAILED, it is the status of the most recent attempt to enable or disable SSE,
    respectively."""

    failure_description: Optional[FailureDescription] = Field(default=UNSET, alias="FailureDescription")


class DeliveryStreamEncryptionConfigurationDict(TypedDict):
    key_arn: NotRequired[str]
    key_type: NotRequired[KeyTypeDeliveryStreamEncryptionConfigurationOrStr]
    status: NotRequired[StatusDeliveryStreamEncryptionConfigurationOrStr]
    failure_description: NotRequired[FailureDescriptionDict]
