from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDeliveryStreamErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDeliveryStreamError:
    def map(self, status_code: int, content: bytes) -> CreateDeliveryStreamErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_delivery_stream_error_mapper: Final[ErrorMapper[CreateDeliveryStreamErrorBody]] = _CreateDeliveryStreamError()
