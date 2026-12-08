from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .delivery_stream_description import DeliveryStreamDescription, DeliveryStreamDescriptionDict


class DescribeDeliveryStreamOutput(SdkBaseModel):
    delivery_stream_description: DeliveryStreamDescription = Field(alias="DeliveryStreamDescription")


class DescribeDeliveryStreamOutputDict(TypedDict):
    delivery_stream_description: DeliveryStreamDescriptionDict
