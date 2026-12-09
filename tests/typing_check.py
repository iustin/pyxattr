"""Static typing checks for xattr-stubs (verified by mypy, not executed)."""

from pathlib import Path, PurePath
import xattr

# Constants and module metadata
_author: str = xattr.__author__
_contact: str = xattr.__contact__
_docformat: str = xattr.__docformat__
_license: str = xattr.__license__
_version: str = xattr.__version__

_c1: int = xattr.XATTR_CREATE
_c2: int = xattr.XATTR_REPLACE
_ns1: bytes = xattr.NS_SECURITY
_ns2: bytes = xattr.NS_SYSTEM
_ns3: bytes = xattr.NS_TRUSTED
_ns4: bytes = xattr.NS_USER

# Valid item types: str, bytes, PathLike, int fd, file object
def _check_valid(path: Path, pure: PurePath) -> None:
    v1: bytes = xattr.get("/tmp/f", "user.a")
    v2: bytes = xattr.get(b"/tmp/f", b"user.a", nofollow=True)
    v3: bytes = xattr.get(path, bytearray(b"a"), namespace=xattr.NS_USER)
    v4: bytes = xattr.get(pure, "user.a", False, b"")
    v5: bytes = xattr.get(3, "user.a")
    with open("/tmp/f", "rb") as f:
        v6: bytes = xattr.get(f, "user.a")

    all1: list[tuple[bytes, bytes]] = xattr.get_all("/tmp/f")
    all2: list[tuple[bytes, bytes]] = xattr.get_all(
        path, nofollow=True, namespace=xattr.NS_USER
    )

    xattr.set("/tmp/f", "user.a", "val")
    xattr.set("/tmp/f", b"user.a", b"val", flags=xattr.XATTR_CREATE)
    xattr.set(
        path,
        "a",
        bytearray(b"val"),
        flags=xattr.XATTR_REPLACE,
        nofollow=True,
        namespace=xattr.NS_USER,
    )

    xattr.remove("/tmp/f", "user.a")
    xattr.remove(path, "a", nofollow=False, namespace=xattr.NS_USER)

    l1: list[bytes] = xattr.list("/tmp/f")
    l2: list[bytes] = xattr.list(path, nofollow=True, namespace=xattr.NS_USER)

    # Deprecated positional-only API
    dv: bytes = xattr.getxattr("/tmp/f", "user.a")
    dv2: bytes = xattr.getxattr("/tmp/f", b"user.a", True)
    xattr.setxattr("/tmp/f", "user.a", b"val")
    xattr.setxattr("/tmp/f", "user.a", "val", xattr.XATTR_CREATE, True)
    xattr.removexattr("/tmp/f", "user.a")
    xattr.removexattr("/tmp/f", "user.a", True)
    dl1: list[bytes] = xattr.listxattr("/tmp/f")
    dl2: list[bytes] = xattr.listxattr("/tmp/f", True)

    _ = (v1, v2, v3, v4, v5, v6, all1, all2, l1, l2, dv, dv2, dl1, dl2)


# Negative checks (verified with --warn-unused-ignores)
def _check_invalid() -> None:
    # Return type is bytes, not str
    _bad_ret: str = xattr.get("/tmp/f", "user.a")  # type: ignore[assignment]
    # namespace cannot be None or str
    xattr.get("/tmp/f", "a", namespace=None)  # type: ignore[arg-type]
    xattr.get("/tmp/f", "a", namespace="user")  # type: ignore[arg-type]
    xattr.list("/tmp/f", namespace=None)  # type: ignore[arg-type]
    xattr.get_all("/tmp/f", namespace="user")  # type: ignore[arg-type]
    # Deprecated functions do not accept keyword arguments
    xattr.getxattr("/tmp/f", attribute="user.a")  # type: ignore[call-arg]
    xattr.listxattr("/tmp/f", nofollow=True)  # type: ignore[call-arg]
    # Invalid item type
    xattr.list(object())  # type: ignore[arg-type]
    _ = _bad_ret
