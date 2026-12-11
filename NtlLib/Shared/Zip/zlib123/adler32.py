# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/adler32.py

Python module, lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/adler32.c` (150 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# adler32.c -- compute the Adler-32 checksum of a data stream
# Copyright (C) 1995-2004 Mark Adler
# For conditions of distribution and use, see copyright notice in zlib.h

# @(#) $Id$

ZLIB_INTERNAL = True
from zlib import *  # noqa: F403 (it is fine)

BASE = 65521 /* largest prime smaller than 65536 */
NMAX = 5552
# NMAX is the largest n such that 255n(n+1)/2 + (n+1)(BASE-1) <= 2^32-1

DO1 = lambda buf,i: {adler += (buf)[i]; sum2 += adler;}
DO2 = lambda buf,i: DO1(buf,i); DO1(buf,i+1);
DO4 = lambda buf,i: DO2(buf,i); DO2(buf,i+2);
DO8 = lambda buf,i: DO4(buf,i); DO4(buf,i+4);
DO16 = lambda buf: DO8(buf,0); DO8(buf,8);

# use NO_DIVIDE if your processor does not do division in hardware
# #ifdef NO_DIVIDE  (preprocessor? i barely know her)
MOD = lambda a: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    { \
if a >= (BASE << 16):
    a -= (BASE << 16)
    \
if a >= (BASE << 15):
    a -= (BASE << 15)
    \
if a >= (BASE << 14):
    a -= (BASE << 14)
    \
if a >= (BASE << 13):
    a -= (BASE << 13)
    \
if a >= (BASE << 12):
    a -= (BASE << 12)
    \
if a >= (BASE << 11):
    a -= (BASE << 11)
    \
if a >= (BASE << 10):
    a -= (BASE << 10)
    \
if a >= (BASE << 9):
    a -= (BASE << 9)
    \
if a >= (BASE << 8):
    a -= (BASE << 8)
    \
if a >= (BASE << 7):
    a -= (BASE << 7)
    \
if a >= (BASE << 6):
    a -= (BASE << 6)
    \
if a >= (BASE << 5):
    a -= (BASE << 5)
    \
if a >= (BASE << 4):
    a -= (BASE << 4)
    \
if a >= (BASE << 3):
    a -= (BASE << 3)
    \
if a >= (BASE << 2):
    a -= (BASE << 2)
    \
if a >= (BASE << 1):
    a -= (BASE << 1)
    \
if a >= BASE:
    a -= BASE
    \
while 0:
    MOD4 = lambda a: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { \
if a >= (BASE << 4):
    a -= (BASE << 4)
    \
if a >= (BASE << 3):
    a -= (BASE << 3)
    \
if a >= (BASE << 2):
    a -= (BASE << 2)
    \
if a >= (BASE << 1):
    a -= (BASE << 1)
    \
if a >= BASE:
    a -= BASE
    \
while 0:
    # #else
    MOD = lambda a: a %= BASE
    MOD4 = lambda a: a %= BASE
    # #endif

    # =========================================================================
    def adler32(adler, buf, len) -> "uLong ZEXPORT":
        adler: "uLong" = None
buf: "Bytef" = None
len: "uInt" = None
    sum2: "long" = None
    n: "unsigned" = None

    # split Adler-32 into component sums
    sum2 = (adler >> 16) & 0xffff
    adler &= 0xffff

    # in case user likes doing a byte at a time, keep it fast
    if len == 1:
        adler += buf[0]
        if adler >= BASE:
            adler -= BASE
        sum2 += adler
        if sum2 >= BASE:
            sum2 -= BASE
        return adler | (sum2 << 16)

    # initial Adler-32 value (deferred check for len == 1 speed)
    if buf == Z_NULL:
        return 1

    # in case short lengths are provided, keep it somewhat fast
    if len < 16:
        while len -= 1:
            adler += *buf += 1
            sum2 += adler
        if adler >= BASE:
            adler -= BASE
        MOD4(sum2); /* only added so many BASE's */
        return adler | (sum2 << 16)

    # do length NMAX blocks -- requires just one modulo operation
    while len >= NMAX:
        len -= NMAX
        n = NMAX / 16
        /* NMAX is divisible by 16 */
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            DO16(buf); /* 16 sums unrolled */
            buf += 16
        if not (n -= 1): break  # end of do-while
        MOD(adler)
        MOD(sum2)

    # do remaining bytes (less than NMAX, still just one modulo)
    if len:
        { /* avoid modulos if none remaining */
    while len >= 16:
        len -= 16
        DO16(buf)
        buf += 16
    while len -= 1:
        adler += *buf += 1
        sum2 += adler
    MOD(adler)
    MOD(sum2)

# return recombined sums
return adler | (sum2 << 16)

# =========================================================================
def adler32_combine(adler1, adler2, len2) -> "uLong ZEXPORT":
    adler1: "uLong" = None
adler2: "uLong" = None
len2: "z_off_t" = None
    sum1: "long" = None
    sum2: "long" = None
    rem: "unsigned" = None

    # the derivation of this formula is left as an exercise for the reader
    rem = (len2 % BASE)
    sum1 = adler1 & 0xffff
    sum2 = rem * sum1
    MOD(sum2)
    sum1 += (adler2 & 0xffff) + BASE - 1
    sum2 += ((adler1 >> 16) & 0xffff) + ((adler2 >> 16) & 0xffff) + BASE - rem
    if sum1 > BASE:
        sum1 -= BASE
    if sum1 > BASE:
        sum1 -= BASE
    if sum2 > (BASE << 1):
        sum2 -= (BASE << 1)
    if sum2 > BASE:
        sum2 -= BASE
    return sum1 | (sum2 << 16)
