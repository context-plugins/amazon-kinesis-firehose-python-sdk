from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UntagDeliveryStreamErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UntagDeliveryStreamError:
    def map(self, status_code: int, content: bytes) -> UntagDeliveryStreamErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


untag_delivery_stream_error_mapper: Final[ErrorMapper[UntagDeliveryStreamErrorBody]] = _UntagDeliveryStreamError()
