# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/zlib113/infblock.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtpng/zlib113/infblock.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# infblock.h -- header to use infblock.c
# Copyright (C) 1995-1998 Mark Adler
# For conditions of distribution and use, see copyright notice in zlib.h

# WARNING: this file should *not* be used by applications. It is
# part of the implementation of the compression library and is
# subject to change. Applications should only use zlib.h.

inflate_blocks_state = object  # forward declaration (python: "what is a forward declaration")
inflate_blocks_statef = struct inflate_blocks_state FAR

extern inflate_blocks_statef * inflate_blocks_new OF(( z_streamp z, check_func c, /* check function */ uInt w)); /* window size */

extern int inflate_blocks OF(( inflate_blocks_statef *, z_streamp , int)); /* initial return code */

extern void inflate_blocks_reset OF(( inflate_blocks_statef *, z_streamp , uLongf *)); /* check value on output */

def OF(z_streamp) -> "int inflate_blocks_free": ...

extern void inflate_set_dictionary OF(( inflate_blocks_statef *s, const Bytef *d, /* dictionary */ uInt n)); /* dictionary length */

def OF(s) -> "int inflate_blocks_sync_point": ...
