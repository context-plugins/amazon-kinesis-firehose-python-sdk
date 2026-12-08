from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delivery_stream_encryption_configuration_input import (
    DeliveryStreamEncryptionConfigurationInput,
    DeliveryStreamEncryptionConfigurationInputDict,
)


class StartDeliveryStreamEncryptionInput(SdkBaseModel):
    delivery_stream_name: str = Field(alias="DeliveryStreamName")
    """The name of the Firehose stream for which you want to enable server-side encryption (SSE)."""

    delivery_stream_encryption_configuration_input: Optional[DeliveryStreamEncryptionConfigurationInput] = Field(
        default=UNSET, alias="DeliveryStreamEncryptionConfigurationInput"
    )


class StartDeliveryStreamEncryptionInputDict(TypedDict):
    delivery_stream_name: str
    delivery_stream_encryption_configuration_input: NotRequired[DeliveryStreamEncryptionConfigurationInputDict]
