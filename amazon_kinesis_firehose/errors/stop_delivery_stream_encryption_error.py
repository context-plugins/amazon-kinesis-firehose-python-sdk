from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopDeliveryStreamEncryptionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopDeliveryStreamEncryptionError:
    def map(self, status_code: int, content: bytes) -> StopDeliveryStreamEncryptionErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_delivery_stream_encryption_error_mapper: Final[
    ErrorMapper[StopDeliveryStreamEncryptionErrorBody]
] = _StopDeliveryStreamEncryptionError()
