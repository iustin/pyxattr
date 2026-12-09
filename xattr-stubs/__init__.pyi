import builtins
from os import PathLike
from typing import Protocol

class _HasFileno(Protocol):
    def fileno(self) -> int: ...

_Item = str | bytes | PathLike[str] | PathLike[bytes] | int | _HasFileno
_Name = str | bytes | bytearray
_Value = str | bytes | bytearray

__author__: str
__contact__: str
__docformat__: str
__license__: str
__version__: str

XATTR_CREATE: int
XATTR_REPLACE: int

NS_SECURITY: bytes
NS_SYSTEM: bytes
NS_TRUSTED: bytes
NS_USER: bytes

def get(
    item: _Item,
    name: _Name,
    nofollow: bool = False,
    namespace: bytes = ...,
) -> bytes: ...
def get_all(
    item: _Item,
    nofollow: bool = False,
    namespace: bytes = ...,
) -> builtins.list[tuple[bytes, bytes]]: ...
def set(
    item: _Item,
    name: _Name,
    value: _Value,
    flags: int = 0,
    nofollow: bool = False,
    namespace: bytes = ...,
) -> None: ...
def remove(
    item: _Item,
    name: _Name,
    nofollow: bool = False,
    namespace: bytes = ...,
) -> None: ...
def list(
    item: _Item,
    nofollow: bool = False,
    namespace: bytes = ...,
) -> builtins.list[bytes]: ...

# Deprecated functions (positional-only arguments)
def getxattr(
    item: _Item,
    attribute: _Name,
    nofollow: bool = False,
    /,
) -> bytes: ...
def setxattr(
    item: _Item,
    name: _Name,
    value: _Value,
    flags: int = 0,
    nofollow: bool = False,
    /,
) -> None: ...
def removexattr(
    item: _Item,
    name: _Name,
    nofollow: bool = False,
    /,
) -> None: ...
def listxattr(
    item: _Item,
    nofollow: bool = False,
    /,
) -> builtins.list[bytes]: ...
