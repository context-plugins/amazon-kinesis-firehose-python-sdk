from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListTagsForDeliveryStreamErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListTagsForDeliveryStreamError:
    def map(self, status_code: int, content: bytes) -> ListTagsForDeliveryStreamErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_tags_for_delivery_stream_error_mapper: Final[
    ErrorMapper[ListTagsForDeliveryStreamErrorBody]
] = _ListTagsForDeliveryStreamError()
