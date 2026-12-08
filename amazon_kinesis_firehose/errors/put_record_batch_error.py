from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutRecordBatchErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutRecordBatchError:
    def map(self, status_code: int, content: bytes) -> PutRecordBatchErrorBody:
        match status_code:
            case 400 | 503:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_record_batch_error_mapper: Final[ErrorMapper[PutRecordBatchErrorBody]] = _PutRecordBatchError()
