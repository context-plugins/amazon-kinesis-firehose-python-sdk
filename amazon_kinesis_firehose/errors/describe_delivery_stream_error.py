from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDeliveryStreamErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDeliveryStreamError:
    def map(self, status_code: int, content: bytes) -> DescribeDeliveryStreamErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_delivery_stream_error_mapper: Final[
    ErrorMapper[DescribeDeliveryStreamErrorBody]
] = _DescribeDeliveryStreamError()
