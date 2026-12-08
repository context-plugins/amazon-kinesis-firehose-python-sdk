from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CopyCommand(SdkBaseModel):
    data_table_name: str = Field(alias="DataTableName")
    """The name of the target table. The table must already exist in the database."""

    data_table_columns: Optional[str] = Field(default=UNSET, alias="DataTableColumns")
    """A comma-separated list of column names."""

    copy_options: Optional[str] = Field(default=UNSET, alias="CopyOptions")
    r"""Optional parameters to use with the Amazon Redshift COPY command. For more information, see the "Optional
    Parameters" section of Amazon Redshift COPY command. Some possible examples that would apply to Firehose are as
    follows: delimiter '\t' lzop; - fields are delimited with "\t" (TAB character) and compressed using lzop. delimiter
    '|' - fields are delimited with "|" (this is the default delimiter). delimiter '|' escape - the delimiter should be
    escaped. fixedwidth 'venueid:3,venuename:25,venuecity:12,venuestate:2,venueseats:6' - fields are fixed width in the
    source, with each width specified"""


class CopyCommandDict(TypedDict):
    data_table_name: str
    data_table_columns: NotRequired[str]
    copy_options: NotRequired[str]
