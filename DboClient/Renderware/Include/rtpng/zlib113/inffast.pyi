# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/zlib113/inffast.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtpng/zlib113/inffast.h` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# inffast.h -- header to use inffast.c
# Copyright (C) 1995-1998 Mark Adler
# For conditions of distribution and use, see copyright notice in zlib.h

# WARNING: this file should *not* be used by applications. It is
# part of the implementation of the compression library and is
# subject to change. Applications should only use zlib.h.

def OF(z_streamp) -> "int inflate_fast": ...
