from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyTypeDeliveryStreamEncryptionConfiguration(str, Enum):
    """Indicates the type of customer master key (CMK) that is used for encryption. The default setting is Amazon Web
    Services_OWNED_CMK. For more information about CMKs, see Customer Master Keys (CMKs)."""

    AWS_OWNED_CMK = "AWS_OWNED_CMK"
    CUSTOMER_MANAGED_CMK = "CUSTOMER_MANAGED_CMK"

    __str__ = str.__str__


KeyTypeDeliveryStreamEncryptionConfigurationOrStr: TypeAlias = Annotated[
    KeyTypeDeliveryStreamEncryptionConfiguration | str,
    open_enum_validator(KeyTypeDeliveryStreamEncryptionConfiguration),
]
