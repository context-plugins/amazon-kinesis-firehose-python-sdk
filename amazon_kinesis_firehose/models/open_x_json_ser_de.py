from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OpenXJsonSerDe(SdkBaseModel):
    convert_dots_in_json_keys_to_underscores: Optional[bool] = Field(
        default=UNSET, alias="ConvertDotsInJsonKeysToUnderscores"
    )
    """When set to true, specifies that the names of the keys include dots and that you want Firehose to replace them
    with underscores. This is useful because Apache Hive does not allow dots in column names. For example, if the JSON
    contains a key whose name is "a.b", you can define the column name to be "a_b" when using this option. The default
    is false."""

    case_insensitive: Optional[bool] = Field(default=UNSET, alias="CaseInsensitive")
    """When set to true, which is the default, Firehose converts JSON keys to lowercase before deserializing them."""

    column_to_json_key_mappings: Optional[dict[str, str]] = Field(default=UNSET, alias="ColumnToJsonKeyMappings")
    """Maps column names to JSON keys that aren't identical to the column names. This is useful when the JSON contains
    keys that are Hive keywords. For example, timestamp is a Hive keyword. If you have a JSON key named timestamp, set
    this parameter to {"ts": "timestamp"} to map this key to a column named ts."""


class OpenXJsonSerDeDict(TypedDict):
    convert_dots_in_json_keys_to_underscores: NotRequired[bool]
    case_insensitive: NotRequired[bool]
    column_to_json_key_mappings: NotRequired[dict[str, str]]
