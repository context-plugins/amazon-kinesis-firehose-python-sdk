from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteDeliveryStreamErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteDeliveryStreamError:
    def map(self, status_code: int, content: bytes) -> DeleteDeliveryStreamErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_delivery_stream_error_mapper: Final[ErrorMapper[DeleteDeliveryStreamErrorBody]] = _DeleteDeliveryStreamError()
