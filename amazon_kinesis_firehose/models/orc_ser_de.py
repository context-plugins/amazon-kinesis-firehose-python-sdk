from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.compression_orc_ser_de import CompressionOrcSerDeOrStr
from .enums.format_version import FormatVersionOrStr


class OrcSerDe(SdkBaseModel):
    stripe_size_bytes: Optional[int] = Field(default=UNSET, alias="StripeSizeBytes")
    """The number of bytes in each stripe. The default is 64 MiB and the minimum is 8 MiB."""

    block_size_bytes: Optional[int] = Field(default=UNSET, alias="BlockSizeBytes")
    """The Hadoop Distributed File System (HDFS) block size. This is useful if you intend to copy the data from Amazon
    S3 to HDFS before querying. The default is 256 MiB and the minimum is 64 MiB. Firehose uses this value for padding
    calculations."""

    row_index_stride: Optional[int] = Field(default=UNSET, alias="RowIndexStride")
    """The number of rows between index entries. The default is 10,000 and the minimum is 1,000."""

    enable_padding: Optional[bool] = Field(default=UNSET, alias="EnablePadding")
    """Set this to true to indicate that you want stripes to be padded to the HDFS block boundaries. This is useful if
    you intend to copy the data from Amazon S3 to HDFS before querying. The default is false."""

    padding_tolerance: Optional[float] = Field(default=UNSET, alias="PaddingTolerance")
    """A number between 0 and 1 that defines the tolerance for block padding as a decimal fraction of stripe size. The
    default value is 0.05, which means 5 percent of stripe size. For the default values of 64 MiB ORC stripes and 256
    MiB HDFS blocks, the default block padding tolerance of 5 percent reserves a maximum of 3.2 MiB for padding within
    the 256 MiB block. In such a case, if the available size within the block is more than 3.2 MiB, a new, smaller
    stripe is inserted to fit within that space. This ensures that no stripe crosses block boundaries and causes remote
    reads within a node-local task."""

    compression: Optional[CompressionOrcSerDeOrStr] = Field(default=UNSET, alias="Compression")
    """The compression code to use over data blocks. The default is SNAPPY."""

    bloom_filter_columns: Optional[list[str]] = Field(default=UNSET, alias="BloomFilterColumns")
    """The column names for which you want Firehose to create bloom filters. The default is null."""

    bloom_filter_false_positive_probability: Optional[float] = Field(
        default=UNSET, alias="BloomFilterFalsePositiveProbability"
    )
    """The Bloom filter false positive probability (FPP). The lower the FPP, the bigger the Bloom filter. The default
    value is 0.05, the minimum is 0, and the maximum is 1."""

    dictionary_key_threshold: Optional[float] = Field(default=UNSET, alias="DictionaryKeyThreshold")
    """Represents the fraction of the total number of non-null rows. To turn off dictionary encoding, set this fraction
    to a number that is less than the number of distinct keys in a dictionary. To always use dictionary encoding, set
    this threshold to 1."""

    format_version: Optional[FormatVersionOrStr] = Field(default=UNSET, alias="FormatVersion")
    """The version of the file to write. The possible values are V0_11 and V0_12. The default is V0_12."""


class OrcSerDeDict(TypedDict):
    stripe_size_bytes: NotRequired[int]
    block_size_bytes: NotRequired[int]
    row_index_stride: NotRequired[int]
    enable_padding: NotRequired[bool]
    padding_tolerance: NotRequired[float]
    compression: NotRequired[CompressionOrcSerDeOrStr]
    bloom_filter_columns: NotRequired[list[str]]
    bloom_filter_false_positive_probability: NotRequired[float]
    dictionary_key_threshold: NotRequired[float]
    format_version: NotRequired[FormatVersionOrStr]
