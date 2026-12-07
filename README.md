# pyxattr

This is the pyxattr module, a Python extension module which gives access
to the extended attributes for filesystem objects available in some
operating systems.

[![GitHub Workflow Status](https://img.shields.io/github/actions/workflow/status/iustin/pyxattr/ci.yml?branch=main)](https://github.com/iustin/pyxattr/actions/workflows/ci.yml)
[![Codecov](https://img.shields.io/codecov/c/github/iustin/pyxattr)](https://codecov.io/gh/iustin/pyxattr)
[![Read the Docs](https://img.shields.io/readthedocs/pyxattr)](https://pyxattr.readthedocs.io/en/latest/?badge=latest)
[![GitHub issues](https://img.shields.io/github/issues/iustin/pyxattr)](https://github.com/iustin/pyxattr/issues)
![GitHub tag (latest by date)](https://img.shields.io/github/v/tag/iustin/pyxattr)
[![GitHub release (latest by date)](https://img.shields.io/github/v/release/iustin/pyxattr)](https://github.com/iustin/pyxattr/releases)
[![PyPI](https://img.shields.io/pypi/v/pyxattr)](https://pypi.org/project/pyxattr/)
![Debian package](https://img.shields.io/debian/v/python-pyxattr)
![Ubuntu package](https://img.shields.io/ubuntu/v/python-pyxattr)
![GitHub Release Date](https://img.shields.io/github/release-date/iustin/pyxattr)
![GitHub commits since latest release](https://img.shields.io/github/commits-since/iustin/pyxattr/latest)
![GitHub last commit](https://img.shields.io/github/last-commit/iustin/pyxattr)
[![OpenSSF Best Practices](https://bestpractices.coreinfrastructure.org/projects/7236/badge)](https://bestpractices.coreinfrastructure.org/projects/7236)

Downloads: go to <https://pyxattr.k1024.org/downloads/>. The source
repository is at <https://github.com/iustin/pyxattr>.

See the `CONTRIBUTING.md` file for details on how to contribute, or
support me on [ko-fi](https://ko-fi.com/iustin).

## Requirements

The current supported Python versions are 3.9+ (tested up to 3.15), or
PyPy versions 3.10+ (tested up to 3.11). For Python 3.7 and 3.8, use
pyxattr 0.8.x.

The library has been written and tested on Linux, kernel v2.4 or
later, with XFS and ext2/ext3/ext4 file systems, and MacOS recent
versions. If any other platform implements the same behaviour,
pyxattr could be used.

To build the module from source, you will need both a Python
development environment/libraries and the C compiler, plus the
setuptools tool installed, and for building the documentation you need
to have Sphinx installed. The exact list of dependencies depends on
the operating system/distribution, but should be something along the
lines of `python3-devel` (RedHat), `python3-all-dev` (Debian), etc.

Alternatively, you can install directly from pip after installing the
above depedencies (C compiler, Python development libraries):

    pip install pyxattr

Or you can install already compiled versions from your distribution,
e.g. in Debian:

    sudo apt install python3-pyxattr

## Security

For reporting security vulnerabilities, please see `SECURITY.md`.

## Basic example

    >>> import xattr
    >>> xattr.list("file.txt")
    [b'user.mime_type']
    >>> xattr.get("file.txt", "user.mime_type")
    b'text/plain'
    >>> xattr.set("file.txt", "user.comment", "Simple text file")
    >>> xattr.list("file.txt")
    [b'user.mime_type', b'user.comment']
    >>> xattr.get_all("file.txt", namespace=xattr.NS_USER)
    [(b'mime_type', b'text/plain'), (b'comment', b'Simple text file')]
    >>> xattr.remove("file.txt", "user.comment")

Attribute names and values are always returned as `bytes`. When passing
them in, you can use either `bytes` or `str` (which is encoded as
UTF-8), so comparisons with returned values need `bytes`, e.g.
`b"text/plain"`. The older `listxattr`, `getxattr`, `setxattr` and
`removexattr` functions still work, but are deprecated.

## License

pyxattr is Copyright 2002-2008, 2012-2015 Iustin Pop.

pyxattr is free software; you can redistribute it and/or modify it under the
terms of the GNU Lesser General Public License as published by the Free
Software Foundation; either version 2.1 of the License, or (at your option) any
later version. See the COPYING file for the full license terms.

Note that previous versions had different licenses: version 0.3 was licensed
under LGPL version 3 (which, I realized later, is not compatible with GPLv2,
hence the change to LGPL 2.1), and even older versions were licensed under GPL
v2 or later.
