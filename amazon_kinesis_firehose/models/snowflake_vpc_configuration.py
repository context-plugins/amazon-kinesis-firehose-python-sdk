from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SnowflakeVpcConfiguration(SdkBaseModel):
    private_link_vpce_id: str = Field(alias="PrivateLinkVpceId")
    """The VPCE ID for Firehose to privately connect with Snowflake. The ID format is
    com.amazonaws.vpce.[region].vpce-svc-. For more information, see Amazon PrivateLink & Snowflake"""


class SnowflakeVpcConfigurationDict(TypedDict):
    private_link_vpce_id: str
