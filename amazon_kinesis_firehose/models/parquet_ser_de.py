from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.compression import CompressionOrStr
from .enums.writer_version import WriterVersionOrStr


class ParquetSerDe(SdkBaseModel):
    block_size_bytes: Optional[int] = Field(default=UNSET, alias="BlockSizeBytes")
    """The Hadoop Distributed File System (HDFS) block size. This is useful if you intend to copy the data from Amazon
    S3 to HDFS before querying. The default is 256 MiB and the minimum is 64 MiB. Firehose uses this value for padding
    calculations."""

    page_size_bytes: Optional[int] = Field(default=UNSET, alias="PageSizeBytes")
    """The Parquet page size. Column chunks are divided into pages. A page is conceptually an indivisible unit (in terms
    of compression and encoding). The minimum value is 64 KiB and the default is 1 MiB."""

    compression: Optional[CompressionOrStr] = Field(default=UNSET, alias="Compression")
    """The compression code to use over data blocks. The possible values are UNCOMPRESSED, SNAPPY, and GZIP, with the
    default being SNAPPY. Use SNAPPY for higher decompression speed. Use GZIP if the compression ratio is more important
    than speed."""

    enable_dictionary_compression: Optional[bool] = Field(default=UNSET, alias="EnableDictionaryCompression")
    """Indicates whether to enable dictionary compression."""

    max_padding_bytes: Optional[int] = Field(default=UNSET, alias="MaxPaddingBytes")
    """The maximum amount of padding to apply. This is useful if you intend to copy the data from Amazon S3 to HDFS
    before querying. The default is 0."""

    writer_version: Optional[WriterVersionOrStr] = Field(default=UNSET, alias="WriterVersion")
    """Indicates the version of row format to output. The possible values are V1 and V2. The default is V1."""


class ParquetSerDeDict(TypedDict):
    block_size_bytes: NotRequired[int]
    page_size_bytes: NotRequired[int]
    compression: NotRequired[CompressionOrStr]
    enable_dictionary_compression: NotRequired[bool]
    max_padding_bytes: NotRequired[int]
    writer_version: NotRequired[WriterVersionOrStr]
