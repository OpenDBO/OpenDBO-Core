# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/bits.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/bits.h` (206 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) Meta Platforms, Inc. and affiliates.
# All rights reserved.
#
# This source code is licensed under both the BSD-style license (found in the
# LICENSE file in the root directory of this source tree) and the GPLv2 (found
# in the COPYING file in the root directory of this source tree).
# You may select, at your option, one of the above-listed licenses.

# #ifndef ZSTD_BITS_H  (preprocessor? i barely know her)
ZSTD_BITS_H = True

from mem import *  # noqa: F403 (it is fine)

def ZSTD_countTrailingZeros32_fallback(val) -> "MEM_STATIC unsigned":
    assert(val != 0)
        DeBruijnBytePos = [0, 1, 28, 2, 29, 14, 24, 3,
        30, 22, 20, 15, 25, 17, 4, 8,
        31, 27, 13, 23, 21, 19, 16, 7,
        26, 12, 18, 6, 11, 5, 10, 9}
        return DeBruijnBytePos[(((val & (0-val)) * 0x077CB531)) >> 27]

def ZSTD_countTrailingZeros32(val) -> "MEM_STATIC unsigned":
    assert(val != 0)
    # #if defined(_MSC_VER)
    # #if STATIC_BMI2
    return _tzcnt_u32(val)
    # #else
    if val != 0:
        r: "long" = None
        _BitScanForward(r, val)
        return r
    else:
        __assume(0); /* Should not reach self code path */
    # #endif
    # #elif defined(__GNUC__) && (__GNUC__ >= 4)
    return __builtin_ctz(val)
    # #elif defined(__ICCARM__)
    return __builtin_ctz(val)
    # #else
    return ZSTD_countTrailingZeros32_fallback(val)
    # #endif

def ZSTD_countLeadingZeros32_fallback(val) -> "MEM_STATIC unsigned":
    assert(val != 0)
        DeBruijnClz = [0, 9, 1, 10, 13, 21, 2, 29,
        11, 14, 16, 18, 22, 25, 3, 30,
        8, 12, 20, 28, 15, 17, 24, 7,
        19, 27, 23, 6, 26, 5, 4, 31}
        val |= val >> 1
        val |= val >> 2
        val |= val >> 4
        val |= val >> 8
        val |= val >> 16
        return 31 - DeBruijnClz[(val * 0x07C4ACDD) >> 27]

def ZSTD_countLeadingZeros32(val) -> "MEM_STATIC unsigned":
    assert(val != 0)
    # #if defined(_MSC_VER)
    # #if STATIC_BMI2
    return _lzcnt_u32(val)
    # #else
    if val != 0:
        r: "long" = None
        _BitScanReverse(r, val)
        return (31 - r)
    else:
        __assume(0); /* Should not reach self code path */
    # #endif
    # #elif defined(__GNUC__) && (__GNUC__ >= 4)
    return __builtin_clz(val)
    # #elif defined(__ICCARM__)
    return __builtin_clz(val)
    # #else
    return ZSTD_countLeadingZeros32_fallback(val)
    # #endif

def ZSTD_countTrailingZeros64(val) -> "MEM_STATIC unsigned":
    assert(val != 0)
    # #if defined(_MSC_VER) && defined(_WIN64)
    # #if STATIC_BMI2
    return _tzcnt_u64(val)
    # #else
    if val != 0:
        r: "long" = None
        _BitScanForward64(r, val)
        return r
    else:
        __assume(0); /* Should not reach self code path */
    # #endif
    # #elif defined(__GNUC__) && (__GNUC__ >= 4) && defined(__LP64__)
    return __builtin_ctzll(val)
    # #elif defined(__ICCARM__)
    return __builtin_ctzll(val)
    # #else
    if True:  # scoped block (python does not have those, so here is an if)
        mostSignificantWord = (val >> 32)
        leastSignificantWord = val
        if leastSignificantWord == 0:
            return 32 + ZSTD_countTrailingZeros32(mostSignificantWord)
        else:
            return ZSTD_countTrailingZeros32(leastSignificantWord)
    # #endif

def ZSTD_countLeadingZeros64(val) -> "MEM_STATIC unsigned":
    assert(val != 0)
    # #if defined(_MSC_VER) && defined(_WIN64)
    # #if STATIC_BMI2
    return _lzcnt_u64(val)
    # #else
    if val != 0:
        r: "long" = None
        _BitScanReverse64(r, val)
        return (63 - r)
    else:
        __assume(0); /* Should not reach self code path */
    # #endif
    # #elif defined(__GNUC__) && (__GNUC__ >= 4)
    return (__builtin_clzll(val))
    # #elif defined(__ICCARM__)
    return (__builtin_clzll(val))
    # #else
    if True:  # scoped block (python does not have those, so here is an if)
        mostSignificantWord = (val >> 32)
        leastSignificantWord = val
        if mostSignificantWord == 0:
            return 32 + ZSTD_countLeadingZeros32(leastSignificantWord)
        else:
            return ZSTD_countLeadingZeros32(mostSignificantWord)
    # #endif

def ZSTD_NbCommonBytes(val) -> "MEM_STATIC unsigned":
    if MEM_isLittleEndian():
        if MEM_64bits():
            return ZSTD_countTrailingZeros64(val) >> 3
        else:
            return ZSTD_countTrailingZeros32(val) >> 3
    else:
        { /* Big Endian CPU */
    if MEM_64bits():
        return ZSTD_countLeadingZeros64(val) >> 3
    else:
        return ZSTD_countLeadingZeros32(val) >> 3

MEM_STATIC unsigned ZSTD_highbit32(U32 val) /* compress, dictBuilder, decodeCorpus */
    assert(val != 0)
    return 31 - ZSTD_countLeadingZeros32(val)

# ZSTD_rotateRight_*():
# Rotates a bitfield to the right by "count" bits.
# https://en.wikipedia.org/w/index.php?title=Circular_shift&oldid=991635599#Implementing_circular_shifts
MEM_STATIC
def ZSTD_rotateRight_U64(value, count) -> "U64":
    assert(count < 64)
    count &= 0x3F
    /* for fickle pattern recognition */
    return (value >> count) | (value << ((0 - count) & 0x3F))

MEM_STATIC
def ZSTD_rotateRight_U32(value, count) -> "U32":
    assert(count < 32)
    count &= 0x1F
    /* for fickle pattern recognition */
    return (value >> count) | (value << ((0 - count) & 0x1F))

MEM_STATIC
def ZSTD_rotateRight_U16(value, count) -> "U16":
    assert(count < 16)
    count &= 0x0F
    /* for fickle pattern recognition */
    return (value >> count) | (value << ((0 - count) & 0x0F))

# #endif /* ZSTD_BITS_H */
