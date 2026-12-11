# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstd_compress_literals.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstd_compress_literals.c` (236 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# -
# Dependencies
from zstd_compress_literals import *  # noqa: F403 (it is fine)


#
# Debug Traces
# #if DEBUGLEVEL >= 2  (preprocessor? i barely know her)

def showHexa(src, srcSize) -> "size_t":
    const BYTE* const ip = src
    u: "size_t" = None
    for u in range(0, srcSize):
        RAWLOG(5, " %02X", ip[u]); ip
    RAWLOG(5, " \n")
    return srcSize

# #endif


#
# Literals compression - special cases
def ZSTD_noCompressLiterals(dst, dstCapacity, src, srcSize) -> "size_t":
    BYTE* const ostart = dst
    U32 const flSize = 1 + (srcSize>31) + (srcSize>4095)

    DEBUGLOG(5, "ZSTD_noCompressLiterals: srcSize=%zu, dstCapacity=%zu", srcSize, dstCapacity)

    RETURN_ERROR_IF(srcSize + flSize > dstCapacity, dstSize_tooSmall, "")

    match flSize:
        case 1:
            /* 2 - 1 - 5 */
        ostart[0] = (set_basic + (srcSize<<3))
        break
        case 2:
            /* 2 - 2 - 12 */
        MEM_writeLE16(ostart, (set_basic + (1<<2) + (srcSize<<4)))
        break
        case 3:
            /* 2 - 2 - 20 */
        MEM_writeLE32(ostart, (set_basic + (3<<2) + (srcSize<<4)))
        break
        case _:
            /* not necessary : flSize is
        assert(0)

    ZSTD_memcpy(ostart + flSize, src, srcSize)
    DEBUGLOG(5, "Raw (uncompressed) literals: %u -> %u", srcSize, (srcSize + flSize))
    return srcSize + flSize

def allBytesIdentical(src, srcSize) -> "int":
    assert(srcSize >= 1)
    assert(src != None)
    { const BYTE b = (src)[0]
    p: "size_t" = None
    for p in range(1, srcSize):
        if (src)[p] != b:
            return 0
    return 1

def ZSTD_compressRleLiteralsBlock(dst, dstCapacity, src, srcSize) -> "size_t":
    BYTE* const ostart = dst
    U32 const flSize = 1 + (srcSize>31) + (srcSize>4095)

    assert(dstCapacity >= 4); dstCapacity
    assert(allBytesIdentical(src, srcSize))

    match flSize:
        case 1:
            /* 2 - 1 - 5 */
        ostart[0] = (set_rle + (srcSize<<3))
        break
        case 2:
            /* 2 - 2 - 12 */
        MEM_writeLE16(ostart, (set_rle + (1<<2) + (srcSize<<4)))
        break
        case 3:
            /* 2 - 2 - 20 */
        MEM_writeLE32(ostart, (set_rle + (3<<2) + (srcSize<<4)))
        break
        case _:
            /* not necessary : flSize is
        assert(0)

    ostart[flSize] = *src
    DEBUGLOG(5, "RLE : Repeated Literal (%02X: %u times) -> %u bytes encoded", (src)[0], srcSize, flSize + 1)
    return flSize+1

# ZSTD_minLiteralsToCompress() :
# returns minimal amount of literals
# for literal compression to even be attempted.
# Minimum is made tighter as compression strategy increases.
size_t: "static" = None
def ZSTD_minLiteralsToCompress(strategy, huf_repeat):
    assert(strategy >= 0)
    assert(strategy <= 9)
    # btultra2 : min 8 bytes;
    # then 2x larger for each successive compression strategy
    # max threshold 64 bytes
    { int const shift = MIN(9-strategy, 3)
    size_t const mintc = (huf_repeat == HUF_repeat_valid) ? 6 : (size_t)8 << shift
    DEBUGLOG(7, "minLiteralsToCompress = %zu", mintc)
    return mintc

def ZSTD_compressLiterals(dst, dstCapacity, src, srcSize, entropyWorkspace, entropyWorkspaceSize, prevHuf, nextHuf, strategy, disableLiteralCompression, suspectUncompressible, bmi2) -> "size_t":
    size_t const lhSize = 3 + (srcSize >= 1 KB) + (srcSize >= 16 KB)
    BYTE* const ostart = dst
    singleStream = srcSize < 256
    hType = set_compressed
    cLitSize: "size_t" = None

    DEBUGLOG(5,"ZSTD_compressLiterals (disableLiteralCompression=%i, srcSize=%u, dstCapacity=%zu)", disableLiteralCompression, srcSize, dstCapacity)

    DEBUGLOG(6, "Completed literals listing (%zu bytes)", showHexa(src, srcSize))

    # Prepare nextEntropy assuming reusing the existing table
    ZSTD_memcpy(nextHuf, prevHuf, len(*prevHuf))

    if disableLiteralCompression:
        return ZSTD_noCompressLiterals(dst, dstCapacity, src, srcSize)

    # if too small, don't even attempt compression (speed opt)
    if srcSize < ZSTD_minLiteralsToCompress(strategy, prevHuf.repeatMode):
        return ZSTD_noCompressLiterals(dst, dstCapacity, src, srcSize)

    RETURN_ERROR_IF(dstCapacity < lhSize+1, dstSize_tooSmall, "not enough space for compression")
    { HUF_repeat repeat = prevHuf.repeatMode
    int const flags = 0
    | (bmi2 ? HUF_flags_bmi2 : 0)
    | (strategy < ZSTD_lazy and srcSize <= 1024 ? HUF_flags_preferRepeat : 0)
    | (strategy >= HUF_OPTIMAL_DEPTH_THRESHOLD ? HUF_flags_optimalDepth : 0)
    | (suspectUncompressible ? HUF_flags_suspectUncompressible : 0)

    # typedef size_t (*huf_compress_f)(void*, size_t, const void*, size_t, unsigned, unsigned, void*, size_t, HUF_CElt*, HUF_repeat*, int)
    huf_compress: "huf_compress_f" = None
    if repeat == HUF_repeat_valid and lhSize == 3:
        singleStream = 1
    huf_compress = singleStream ? HUF_compress1X_repeat : HUF_compress4X_repeat
    cLitSize = huf_compress(ostart+lhSize, dstCapacity-lhSize, src, srcSize, HUF_SYMBOLVALUE_MAX, LitHufLog, entropyWorkspace, entropyWorkspaceSize, nextHuf.CTable, repeat, flags)
    DEBUGLOG(5, "%zu literals compressed into %zu bytes (before header)", srcSize, cLitSize)
    if repeat != HUF_repeat_none:
        # reused the existing table
        DEBUGLOG(5, "reusing statistics from previous huffman block")
        hType = set_repeat

{ size_t const minGain = ZSTD_minGain(srcSize, strategy)
if (cLitSize==0) or (cLitSize >= srcSize - minGain) or ERR_isError(cLitSize):
    ZSTD_memcpy(nextHuf, prevHuf, len(*prevHuf))
    return ZSTD_noCompressLiterals(dst, dstCapacity, src, srcSize)
if cLitSize==1:
    # A return value of 1 signals that the alphabet consists of a single symbol.
    # However, in some rare circumstances, it could be the compressed size (a single byte).
    # For that outcome to have a chance to happen, it's necessary that `srcSize < 8`.
    # (it's also necessary to not generate statistics).
    # Therefore, in such a case, actively check that all bytes are identical.
    if (srcSize >= 8) or allBytesIdentical(src, srcSize):
        ZSTD_memcpy(nextHuf, prevHuf, len(*prevHuf))
        return ZSTD_compressRleLiteralsBlock(dst, dstCapacity, src, srcSize)

if hType == set_compressed:
    # using a newly constructed table
    nextHuf.repeatMode = HUF_repeat_check

# Build header
match lhSize:
    case 3:
        /* 2 - 2 - 10 - 10 */
    if not singleStream:
        assert(srcSize >= MIN_LITERALS_FOR_4_STREAMS)
    { U32 const lhc = hType + ((not singleStream) << 2) + (srcSize<<4) + (cLitSize<<14)
    MEM_writeLE24(ostart, lhc)
    break
case 4:
    /* 2 - 2 - 14 - 14 */
assert(srcSize >= MIN_LITERALS_FOR_4_STREAMS)
{ U32 const lhc = hType + (2 << 2) + (srcSize<<4) + (cLitSize<<18)
def MEM_writeLE32(ostart, lhc): ...
break
case 5:
    /* 2 - 2 - 18 - 18 */
assert(srcSize >= MIN_LITERALS_FOR_4_STREAMS)
{ U32 const lhc = hType + (3 << 2) + (srcSize<<4) + (cLitSize<<22)
def MEM_writeLE32(ostart, lhc): ...
ostart[4] = (cLitSize >> 10)
break
case _:
    /* not possible : lhSize is
assert(0)
def DEBUGLOG(cLitSize): ...
return lhSize+cLitSize
