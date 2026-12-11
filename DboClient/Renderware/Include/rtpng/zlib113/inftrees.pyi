# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/zlib113/inftrees.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtpng/zlib113/inftrees.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# inftrees.h -- header to use inftrees.c
# Copyright (C) 1995-1998 Mark Adler
# For conditions of distribution and use, see copyright notice in zlib.h

# WARNING: this file should *not* be used by applications. It is
# part of the implementation of the compression library and is
# subject to change. Applications should only use zlib.h.

# Huffman code lookup table entry--this entry is four bytes for machines
# that have 16-bit pointers (e.g. PC's in the small or medium model).

inflate_huft = struct inflate_huft_s FAR

@dataclass  # was a struct
class inflate_huft_s:
    # union  (no idea what this block is)
    if True:
        # struct  (no idea what this block is)
        if True:
            Exop: "Byte" = None
            /* number of extra bits or operation */
            Bits: "Byte" = None
            /* number of bits in self code or subcode */
        uInt pad; /* pad structure to a power of 2 (4 bytes for */ } word; /* 16-bit, 8 bytes for 32-bit int's) */
        base: "uInt" = None
        /* literal, length base, distance base,
        or table offset */

    # Maximum size of dynamic tree.  The maximum found in a long but non-
    # exhaustive search was 1004 huft structures (850 for length/literals and 154 for distances, the latter actually the result of an exhaustive search).  The actual maximum is not known, but the
    # value below is more than safe.
    MANY = 1440

    extern int inflate_trees_bits OF(( uIntf *, /* 19 code lengths */ uIntf *, /* bits tree desired/actual depth */ inflate_huft * FAR *, /* bits tree result */ inflate_huft *, /* space for trees */ z_streamp)); /* for messages */

    extern int inflate_trees_dynamic OF(( uInt, /* number of literal/length codes */ uInt, /* number of distance codes */ uIntf *, /* that many code lengths */ uIntf *, /* literal desired/actual bit depth */ uIntf *, /* distance desired/actual bit depth */ inflate_huft * FAR *, /* literal/length tree result */ inflate_huft * FAR *, /* distance tree result */ inflate_huft *, /* space for trees */ z_streamp)); /* for messages */

    extern int inflate_trees_fixed OF(( uIntf *, /* literal desired/actual bit depth */ uIntf *, /* distance desired/actual bit depth */ inflate_huft * FAR *, /* literal/length tree result */ inflate_huft * FAR *, /* distance tree result */ z_streamp)); /* for memory allocation */
