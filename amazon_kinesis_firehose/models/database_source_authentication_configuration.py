from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .secrets_manager_configuration import SecretsManagerConfiguration, SecretsManagerConfigurationDict


class DatabaseSourceAuthenticationConfiguration(SdkBaseModel):
    secrets_manager_configuration: SecretsManagerConfiguration = Field(alias="SecretsManagerConfiguration")


class DatabaseSourceAuthenticationConfigurationDict(TypedDict):
    secrets_manager_configuration: SecretsManagerConfigurationDict
