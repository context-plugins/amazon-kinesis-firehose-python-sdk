from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NoEncryptionConfig(str, Enum):
    """Specifically override existing encryption information to ensure that no encryption is used."""

    NO_ENCRYPTION = "NoEncryption"

    __str__ = str.__str__


NoEncryptionConfigOrStr: TypeAlias = Annotated[NoEncryptionConfig | str, open_enum_validator(NoEncryptionConfig)]
