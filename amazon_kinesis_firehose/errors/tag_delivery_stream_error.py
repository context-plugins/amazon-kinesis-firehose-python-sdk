from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TagDeliveryStreamErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TagDeliveryStreamError:
    def map(self, status_code: int, content: bytes) -> TagDeliveryStreamErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tag_delivery_stream_error_mapper: Final[ErrorMapper[TagDeliveryStreamErrorBody]] = _TagDeliveryStreamError()
