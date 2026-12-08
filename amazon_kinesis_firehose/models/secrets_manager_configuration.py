from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecretsManagerConfiguration(SdkBaseModel):
    secret_arn: Optional[str] = Field(default=UNSET, alias="SecretARN")
    """The ARN of the secret that stores your credentials. It must be in the same region as the Firehose stream and the
    role. The secret ARN can reside in a different account than the Firehose stream and role as Firehose supports
    cross-account secret access. This parameter is required when Enabled is set to True."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleARN")
    """Specifies the role that Firehose assumes when calling the Secrets Manager API operation. When you provide the
    role, it overrides any destination specific role defined in the destination configuration. If you do not provide the
    then we use the destination specific role. This parameter is required for Splunk."""

    enabled: bool = Field(alias="Enabled")
    """Specifies whether you want to use the secrets manager feature. When set as True the secrets manager configuration
    overwrites the existing secrets in the destination configuration. When it's set to False Firehose falls back to the
    credentials in the destination configuration."""


class SecretsManagerConfigurationDict(TypedDict):
    secret_arn: NotRequired[str]
    role_arn: NotRequired[str]
    enabled: bool
