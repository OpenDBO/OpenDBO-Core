# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/inffast.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/inffast.h` (12 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# inffast.h -- header to use inffast.c
# Copyright (C) 1995-2003 Mark Adler
# For conditions of distribution and use, see copyright notice in zlib.h

# WARNING: this file should *not* be used by applications. It is
# part of the implementation of the compression library and is
# subject to change. Applications should only use zlib.h.

def OF(start) -> "void inflate_fast": ...
