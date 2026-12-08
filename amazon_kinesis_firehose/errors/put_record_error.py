from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutRecordErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutRecordError:
    def map(self, status_code: int, content: bytes) -> PutRecordErrorBody:
        match status_code:
            case 400 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_record_error_mapper: Final[ErrorMapper[PutRecordErrorBody]] = _PutRecordError()
