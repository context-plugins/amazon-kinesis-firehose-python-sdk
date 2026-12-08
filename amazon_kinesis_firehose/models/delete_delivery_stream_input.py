from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteDeliveryStreamInput(SdkBaseModel):
    delivery_stream_name: str = Field(alias="DeliveryStreamName")
    """The name of the Firehose stream."""

    allow_force_delete: Optional[bool] = Field(default=UNSET, alias="AllowForceDelete")
    """Set this to true if you want to delete the Firehose stream even if Firehose is unable to retire the grant for the
    CMK. Firehose might be unable to retire the grant due to a customer error, such as when the CMK or the grant are in
    an invalid state. If you force deletion, you can then use the RevokeGrant operation to revoke the grant you gave to
    Firehose. If a failure to retire the grant happens due to an Amazon Web Services KMS issue, Firehose keeps retrying
    the delete operation. The default value is false."""


class DeleteDeliveryStreamInputDict(TypedDict):
    delivery_stream_name: str
    allow_force_delete: NotRequired[bool]
