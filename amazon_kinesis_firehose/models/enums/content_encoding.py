from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContentEncoding(str, Enum):
    """Firehose uses the content encoding to compress the body of a request before sending the request to the
    destination. For more information, see Content-Encoding in MDN Web Docs, the official Mozilla documentation."""

    NONE = "NONE"
    GZIP = "GZIP"

    __str__ = str.__str__


ContentEncodingOrStr: TypeAlias = Annotated[ContentEncoding | str, open_enum_validator(ContentEncoding)]
