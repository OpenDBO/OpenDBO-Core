# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/zlib113/infcodes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtpng/zlib113/infcodes.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# infcodes.h -- header to use infcodes.c
# Copyright (C) 1995-1998 Mark Adler
# For conditions of distribution and use, see copyright notice in zlib.h

# WARNING: this file should *not* be used by applications. It is
# part of the implementation of the compression library and is
# subject to change. Applications should only use zlib.h.

inflate_codes_state = object  # forward declaration (python: "what is a forward declaration")
inflate_codes_statef = struct inflate_codes_state FAR

def OF(z_streamp) -> "inflate_codes_statef *inflate_codes_new": ...

def OF(int) -> "int inflate_codes": ...

def OF(z_streamp) -> "void inflate_codes_free": ...
