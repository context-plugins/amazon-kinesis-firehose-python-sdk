from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.connectivity import ConnectivityOrStr


class AuthenticationConfiguration(SdkBaseModel):
    role_arn: str = Field(alias="RoleARN")
    """The ARN of the role used to access the Amazon MSK cluster."""

    connectivity: ConnectivityOrStr = Field(alias="Connectivity")
    """The type of connectivity used to access the Amazon MSK cluster."""


class AuthenticationConfigurationDict(TypedDict):
    role_arn: str
    connectivity: ConnectivityOrStr
