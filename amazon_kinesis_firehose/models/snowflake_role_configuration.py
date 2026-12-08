from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SnowflakeRoleConfiguration(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Enable Snowflake role"""

    snowflake_role: Optional[str] = Field(default=UNSET, alias="SnowflakeRole")
    """The Snowflake role you wish to configure"""


class SnowflakeRoleConfigurationDict(TypedDict):
    enabled: NotRequired[bool]
    snowflake_role: NotRequired[str]
