from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParameterName(str, Enum):
    """The name of the parameter. Currently the following default values are supported: 3 for NumberOfRetries and 60 for
    the BufferIntervalInSeconds. The BufferSizeInMBs ranges between 0.2 MB and up to 3MB. The default buffering hint is
    1MB for all destinations, except Splunk. For Splunk, the default buffering hint is 256 KB."""

    LAMBDA_ARN = "LambdaArn"
    NUMBER_OF_RETRIES = "NumberOfRetries"
    METADATA_EXTRACTION_QUERY = "MetadataExtractionQuery"
    JSON_PARSING_ENGINE = "JsonParsingEngine"
    ROLE_ARN = "RoleArn"
    BUFFER_SIZE_IN_MBS = "BufferSizeInMBs"
    BUFFER_INTERVAL_IN_SECONDS = "BufferIntervalInSeconds"
    SUB_RECORD_TYPE = "SubRecordType"
    DELIMITER = "Delimiter"
    COMPRESSION_FORMAT = "CompressionFormat"
    DATA_MESSAGE_EXTRACTION = "DataMessageExtraction"

    __str__ = str.__str__


ParameterNameOrStr: TypeAlias = Annotated[ParameterName | str, open_enum_validator(ParameterName)]
