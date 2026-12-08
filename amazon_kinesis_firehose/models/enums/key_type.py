from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyType(str, Enum):
    """Indicates the type of customer master key (CMK) to use for encryption. The default setting is Amazon Web
    Services_OWNED_CMK. For more information about CMKs, see Customer Master Keys (CMKs). When you invoke
    CreateDeliveryStream or StartDeliveryStreamEncryption with KeyType set to CUSTOMER_MANAGED_CMK, Firehose invokes the
    Amazon KMS operation CreateGrant to create a grant that allows the Firehose service to use the customer managed CMK
    to perform encryption and decryption. Firehose manages that grant. When you invoke StartDeliveryStreamEncryption to
    change the CMK for a Firehose stream that is"""

    AWS_OWNED_CMK = "AWS_OWNED_CMK"
    CUSTOMER_MANAGED_CMK = "CUSTOMER_MANAGED_CMK"

    __str__ = str.__str__


KeyTypeOrStr: TypeAlias = Annotated[KeyType | str, open_enum_validator(KeyType)]
