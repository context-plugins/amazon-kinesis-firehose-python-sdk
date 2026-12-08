from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .input_format_configuration import InputFormatConfiguration, InputFormatConfigurationDict
from .output_format_configuration import OutputFormatConfiguration, OutputFormatConfigurationDict
from .schema_configuration import SchemaConfiguration, SchemaConfigurationDict


class DataFormatConversionConfiguration(SdkBaseModel):
    schema_configuration: Optional[SchemaConfiguration] = Field(default=UNSET, alias="SchemaConfiguration")
    input_format_configuration: Optional[InputFormatConfiguration] = Field(
        default=UNSET, alias="InputFormatConfiguration"
    )
    output_format_configuration: Optional[OutputFormatConfiguration] = Field(
        default=UNSET, alias="OutputFormatConfiguration"
    )
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Defaults to true. Set it to false if you want to disable format conversion while preserving the configuration
    details."""


class DataFormatConversionConfigurationDict(TypedDict):
    schema_configuration: NotRequired[SchemaConfigurationDict]
    input_format_configuration: NotRequired[InputFormatConfigurationDict]
    output_format_configuration: NotRequired[OutputFormatConfigurationDict]
    enabled: NotRequired[bool]
