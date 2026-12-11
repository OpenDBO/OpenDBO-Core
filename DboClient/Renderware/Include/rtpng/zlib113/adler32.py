# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/zlib113/adler32.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtpng/zlib113/adler32.c` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# adler32.c -- compute the Adler-32 checksum of a data stream
# Copyright (C) 1995-1998 Mark Adler
# For conditions of distribution and use, see copyright notice in zlib.h

# @(#) $Id: //RenderWare/RW37Active/rwsdk/tool/png/zlib113/adler32.c#1 $

from zlib import *  # noqa: F403 (it is fine)

BASE = 65521 /* largest prime smaller than 65536 */
NMAX = 5552
# NMAX is the largest n such that 255n(n+1)/2 + (n+1)(BASE-1) <= 2^32-1

DO1 = lambda buf,i: {s1 += buf[i]; s2 += s1;}
DO2 = lambda buf,i: DO1(buf,i); DO1(buf,i+1);
DO4 = lambda buf,i: DO2(buf,i); DO2(buf,i+2);
DO8 = lambda buf,i: DO4(buf,i); DO4(buf,i+4);
DO16 = lambda buf: DO8(buf,0); DO8(buf,8);

# =========================================================================
def adler32(adler, buf, len) -> "uLong ZEXPORT":
    adler: "uLong" = None
buf: "Bytef" = None
len: "uInt" = None
    s1 = adler & 0xffff
    s2 = (adler >> 16) & 0xffff
    k: "int" = None

    if buf == Z_NULL:
        return 1

    while len > 0:
        k = len < NMAX ? len : NMAX
        len -= k
        while k >= 16:
            DO16(buf)
            buf += 16
            k -= 16
        if k != 0:
            do
            s1 += *buf += 1
            s2 += s1
        if not (k -= 1): break  # end of do-while
        s1 %= BASE
        s2 %= BASE
    return (s2 << 16) | s1
