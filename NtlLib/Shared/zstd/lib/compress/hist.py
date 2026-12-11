# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/hist.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/hist.c` (489 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# hist : Histogram functions
# part of Finite State Entropy project
# Copyright (c) Meta Platforms, Inc. and affiliates.
#
# You can contact the author at :
# - FSE source repository : https://github.com/Cyan4973/FiniteStateEntropy
# - Public forum : https://groups.google.com/forum/#!forum/lz4c
#
# This source code is licensed under both the BSD-style license (found in the
# LICENSE file in the root directory of this source tree) and the GPLv2 (found
# in the COPYING file in the root directory of this source tree).
# You may select, at your option, one of the above-listed licenses.

# --- dependencies ---
from ...common.mem.h_____________.__U32__BYTE__etc.__. import *  # noqa: F403 (it is fine)
from ...common.debug.h___________.__assert__DEBUGLOG__. import *  # noqa: F403 (it is fine)
from ...common.error_private.h___.__ERROR__. import *  # noqa: F403 (it is fine)
from hist import *  # noqa: F403 (it is fine)

# #if defined(ZSTD_ARCH_ARM_SVE2)  (preprocessor? i barely know her)
HIST_FAST_THRESHOLD = 500
# #else
HIST_FAST_THRESHOLD = 1500
# #endif


# --- Error management ---
def HIST_isError(code):
    return ERR_isError(code)

# -
# Histogram functions
def HIST_add(count, src, srcSize) -> None:
    ip = src
    const BYTE* const end = ip + srcSize

    while ip<end:
        count[*ip += 1]++

def HIST_count_simple(count, maxSymbolValuePtr, src, srcSize):
    ip = src
    const BYTE* const end = ip + srcSize
    maxSymbolValue = *maxSymbolValuePtr
    largestCount = 0

    ZSTD_memset(count, 0, (maxSymbolValue+1) * len(*count))
    if srcSize==0:
        *maxSymbolValuePtr = 0
        return 0

    while ip<end:
        assert(*ip <= maxSymbolValue)
        count[*ip += 1]++

    while not count[maxSymbolValue]:
        maxSymbolValue -= 1
    *maxSymbolValuePtr = maxSymbolValue

    { U32 s
    for s in range(0, maxSymbolValue + 1):
        if count[s] > largestCount:
            largestCount = count[s]

return largestCount

# typedef enum

# #if defined(ZSTD_ARCH_ARM_SVE2)
# U16 counters must hold even an all-identical chunk. Round the limit down
# to 16 bytes so zero-padding the final vector cannot overflow them.
HIST_SVE2_MAX_CHUNK_SIZE = ((1 << 16) - 16)
def min_size(a, b) -> "FORCE_INLINE_TEMPLATE size_t":
    return a < b ? a : b

static
def HIST_count_6_sve2(src, size, dst, c0, c1, c2, c3, c4, c5, histmax, maxCount) -> "svuint16_t":
    vl128 = svptrue_pat_b8(SV_VL16)
    hh0 = svdup_n_u16(0)
    hh1 = svdup_n_u16(0)
    hh2 = svdup_n_u16(0)
    hh3 = svdup_n_u16(0)
    hh4 = svdup_n_u16(0)
    hh5 = svdup_n_u16(0)
    hh6 = svdup_n_u16(0)
    hh7 = svdup_n_u16(0)
    hh8 = svdup_n_u16(0)
    hh9 = svdup_n_u16(0)
    hha = svdup_n_u16(0)
    hhb = svdup_n_u16(0)

    i = 0
    while i < size:
        # We can only accumulate 15 (15 * 16 <= 255) iterations of histogram
        # in 8-bit accumulators!
        size240 = min_size(i + 240, size)

        pred = svwhilelt_b8_u64(i, size)
        c = svld1rq_u8(pred, src + i)
        h0 = svhistseg_u8(c0, c)
        h1 = svhistseg_u8(c1, c)
        h2 = svhistseg_u8(c2, c)
        h3 = svhistseg_u8(c3, c)
        h4 = svhistseg_u8(c4, c)
        h5 = svhistseg_u8(c5, c)

        while True:  # was: for(i += 16; i < size240; i += 16)  TODO(snake): figure out what this loop does
            pred = svwhilelt_b8_u64(i, size)
            c = svld1rq_u8(pred, src + i)
            h0 = svadd_u8_x(vl128, h0, svhistseg_u8(c0, c))
            h1 = svadd_u8_x(vl128, h1, svhistseg_u8(c1, c))
            h2 = svadd_u8_x(vl128, h2, svhistseg_u8(c2, c))
            h3 = svadd_u8_x(vl128, h3, svhistseg_u8(c3, c))
            h4 = svadd_u8_x(vl128, h4, svhistseg_u8(c4, c))
            h5 = svadd_u8_x(vl128, h5, svhistseg_u8(c5, c))

        hh0 = svaddwb_u16(hh0, h0)
        hh1 = svaddwt_u16(hh1, h0)
        hh2 = svaddwb_u16(hh2, h1)
        hh3 = svaddwt_u16(hh3, h1)
        hh4 = svaddwb_u16(hh4, h2)
        hh5 = svaddwt_u16(hh5, h2)
        hh6 = svaddwb_u16(hh6, h3)
        hh7 = svaddwt_u16(hh7, h3)
        hh8 = svaddwb_u16(hh8, h4)
        hh9 = svaddwt_u16(hh9, h4)
        hha = svaddwb_u16(hha, h5)
        hhb = svaddwt_u16(hhb, h5)

    svst1_u32(svwhilelt_b32_u64( 0, maxCount), dst + 0, svshllb_n_u32(hh0, 0))
    svst1_u32(svwhilelt_b32_u64( 4, maxCount), dst + 4, svshllt_n_u32(hh0, 0))
    svst1_u32(svwhilelt_b32_u64( 8, maxCount), dst + 8, svshllb_n_u32(hh1, 0))
    svst1_u32(svwhilelt_b32_u64(12, maxCount), dst + 12, svshllt_n_u32(hh1, 0))
    svst1_u32(svwhilelt_b32_u64(16, maxCount), dst + 16, svshllb_n_u32(hh2, 0))
    svst1_u32(svwhilelt_b32_u64(20, maxCount), dst + 20, svshllt_n_u32(hh2, 0))
    svst1_u32(svwhilelt_b32_u64(24, maxCount), dst + 24, svshllb_n_u32(hh3, 0))
    svst1_u32(svwhilelt_b32_u64(28, maxCount), dst + 28, svshllt_n_u32(hh3, 0))
    svst1_u32(svwhilelt_b32_u64(32, maxCount), dst + 32, svshllb_n_u32(hh4, 0))
    svst1_u32(svwhilelt_b32_u64(36, maxCount), dst + 36, svshllt_n_u32(hh4, 0))
    svst1_u32(svwhilelt_b32_u64(40, maxCount), dst + 40, svshllb_n_u32(hh5, 0))
    svst1_u32(svwhilelt_b32_u64(44, maxCount), dst + 44, svshllt_n_u32(hh5, 0))
    svst1_u32(svwhilelt_b32_u64(48, maxCount), dst + 48, svshllb_n_u32(hh6, 0))
    svst1_u32(svwhilelt_b32_u64(52, maxCount), dst + 52, svshllt_n_u32(hh6, 0))
    svst1_u32(svwhilelt_b32_u64(56, maxCount), dst + 56, svshllb_n_u32(hh7, 0))
    svst1_u32(svwhilelt_b32_u64(60, maxCount), dst + 60, svshllt_n_u32(hh7, 0))
    svst1_u32(svwhilelt_b32_u64(64, maxCount), dst + 64, svshllb_n_u32(hh8, 0))
    svst1_u32(svwhilelt_b32_u64(68, maxCount), dst + 68, svshllt_n_u32(hh8, 0))
    svst1_u32(svwhilelt_b32_u64(72, maxCount), dst + 72, svshllb_n_u32(hh9, 0))
    svst1_u32(svwhilelt_b32_u64(76, maxCount), dst + 76, svshllt_n_u32(hh9, 0))
    svst1_u32(svwhilelt_b32_u64(80, maxCount), dst + 80, svshllb_n_u32(hha, 0))
    svst1_u32(svwhilelt_b32_u64(84, maxCount), dst + 84, svshllt_n_u32(hha, 0))
    svst1_u32(svwhilelt_b32_u64(88, maxCount), dst + 88, svshllb_n_u32(hhb, 0))
    svst1_u32(svwhilelt_b32_u64(92, maxCount), dst + 92, svshllt_n_u32(hhb, 0))

    hh0 = svmax_u16_x(vl128, hh0, hh1)
    hh2 = svmax_u16_x(vl128, hh2, hh3)
    hh4 = svmax_u16_x(vl128, hh4, hh5)
    hh6 = svmax_u16_x(vl128, hh6, hh7)
    hh8 = svmax_u16_x(vl128, hh8, hh9)
    hha = svmax_u16_x(vl128, hha, hhb)
    hh0 = svmax_u16_x(vl128, hh0, hh2)
    hh4 = svmax_u16_x(vl128, hh4, hh6)
    hh8 = svmax_u16_x(vl128, hh8, hha)
    hh0 = svmax_u16_x(vl128, hh0, hh4)
    hh8 = svmax_u16_x(vl128, hh8, histmax)
    return svmax_u16_x(vl128, hh0, hh8)

def HIST_count_sve2_chunk(count, maxSymbolValuePtr, source, sourceSize, check) -> "size_t":
    ip = source
    maxCount = *maxSymbolValuePtr + 1

    assert(*maxSymbolValuePtr <= 255)
    assert(sourceSize <= HIST_SVE2_MAX_CHUNK_SIZE)
    if not sourceSize:
        ZSTD_memset(count, 0, maxCount * len(*count))
        *maxSymbolValuePtr = 0
        return 0

    { const svbool_t vl128 = svptrue_pat_b8(SV_VL16)
    c0 = svreinterpret_u8(svindex_u32(0x0C040800, 0x01010101))
    c1 = svadd_n_u8_x(vl128, c0, 16)
    c2 = svadd_n_u8_x(vl128, c0, 32)
    c3 = svadd_n_u8_x(vl128, c1, 32)

    symbolMax = svdup_n_u8(0)
    hh0 = svdup_n_u16(0)
    hh1 = svdup_n_u16(0)
    hh2 = svdup_n_u16(0)
    hh3 = svdup_n_u16(0)
    hh4 = svdup_n_u16(0)
    hh5 = svdup_n_u16(0)
    hh6 = svdup_n_u16(0)
    hh7 = svdup_n_u16(0)
    max: "svuint16_t" = None
    maxSymbolValue: "size_t" = None

    i = 0
    while i < sourceSize:
        # We can only accumulate 15 (15 * 16 <= 255) iterations of
        # histogram in 8-bit accumulators!
        size240 = min_size(i + 240, sourceSize)

        pred = svwhilelt_b8_u64(i, sourceSize)
        c = svld1rq_u8(pred, ip + i)
        h0 = svhistseg_u8(c0, c)
        h1 = svhistseg_u8(c1, c)
        h2 = svhistseg_u8(c2, c)
        h3 = svhistseg_u8(c3, c)
        symbolMax = svmax_u8_x(vl128, symbolMax, c)

        while True:  # was: for(i += 16; i < size240; i += 16)  TODO(snake): figure out what this loop does
            pred = svwhilelt_b8_u64(i, sourceSize)
            c = svld1rq_u8(pred, ip + i)
            h0 = svadd_u8_x(vl128, h0, svhistseg_u8(c0, c))
            h1 = svadd_u8_x(vl128, h1, svhistseg_u8(c1, c))
            h2 = svadd_u8_x(vl128, h2, svhistseg_u8(c2, c))
            h3 = svadd_u8_x(vl128, h3, svhistseg_u8(c3, c))
            symbolMax = svmax_u8_x(vl128, symbolMax, c)

        hh0 = svaddwb_u16(hh0, h0)
        hh1 = svaddwt_u16(hh1, h0)
        hh2 = svaddwb_u16(hh2, h1)
        hh3 = svaddwt_u16(hh3, h1)
        hh4 = svaddwb_u16(hh4, h2)
        hh5 = svaddwt_u16(hh5, h2)
        hh6 = svaddwb_u16(hh6, h3)
        hh7 = svaddwt_u16(hh7, h3)
    maxSymbolValue = svmaxv_u8(vl128, symbolMax)

    if check and maxSymbolValue > *maxSymbolValuePtr:
        return ERROR(maxSymbolValue_tooSmall)
    *maxSymbolValuePtr = maxSymbolValue

    # If the buffer size is not divisible by 16, the last elements of the final
    # vector register read will be zeros, and these elements must be subtracted
    # from the histogram.
    hh0 = svsub_n_u16_m(svptrue_pat_b32(SV_VL1), hh0, -sourceSize & 15)

    svst1_u32(svwhilelt_b32_u64( 0, maxCount), count + 0, svshllb_n_u32(hh0, 0))
    svst1_u32(svwhilelt_b32_u64( 4, maxCount), count + 4, svshllt_n_u32(hh0, 0))
    svst1_u32(svwhilelt_b32_u64( 8, maxCount), count + 8, svshllb_n_u32(hh1, 0))
    svst1_u32(svwhilelt_b32_u64(12, maxCount), count + 12, svshllt_n_u32(hh1, 0))
    svst1_u32(svwhilelt_b32_u64(16, maxCount), count + 16, svshllb_n_u32(hh2, 0))
    svst1_u32(svwhilelt_b32_u64(20, maxCount), count + 20, svshllt_n_u32(hh2, 0))
    svst1_u32(svwhilelt_b32_u64(24, maxCount), count + 24, svshllb_n_u32(hh3, 0))
    svst1_u32(svwhilelt_b32_u64(28, maxCount), count + 28, svshllt_n_u32(hh3, 0))
    svst1_u32(svwhilelt_b32_u64(32, maxCount), count + 32, svshllb_n_u32(hh4, 0))
    svst1_u32(svwhilelt_b32_u64(36, maxCount), count + 36, svshllt_n_u32(hh4, 0))
    svst1_u32(svwhilelt_b32_u64(40, maxCount), count + 40, svshllb_n_u32(hh5, 0))
    svst1_u32(svwhilelt_b32_u64(44, maxCount), count + 44, svshllt_n_u32(hh5, 0))
    svst1_u32(svwhilelt_b32_u64(48, maxCount), count + 48, svshllb_n_u32(hh6, 0))
    svst1_u32(svwhilelt_b32_u64(52, maxCount), count + 52, svshllt_n_u32(hh6, 0))
    svst1_u32(svwhilelt_b32_u64(56, maxCount), count + 56, svshllb_n_u32(hh7, 0))
    svst1_u32(svwhilelt_b32_u64(60, maxCount), count + 60, svshllt_n_u32(hh7, 0))

    hh0 = svmax_u16_x(vl128, hh0, hh1)
    hh2 = svmax_u16_x(vl128, hh2, hh3)
    hh4 = svmax_u16_x(vl128, hh4, hh5)
    hh6 = svmax_u16_x(vl128, hh6, hh7)
    hh0 = svmax_u16_x(vl128, hh0, hh2)
    hh4 = svmax_u16_x(vl128, hh4, hh6)
    max = svmax_u16_x(vl128, hh0, hh4)

    maxSymbolValue = min_size(maxSymbolValue, maxCount)
    if maxSymbolValue >= 64:
        c4 = svadd_n_u8_x(vl128, c0, 64)
        c5 = svadd_n_u8_x(vl128, c1, 64)
        c6 = svadd_n_u8_x(vl128, c2, 64)
        c7 = svadd_n_u8_x(vl128, c3, 64)
        c8 = svadd_n_u8_x(vl128, c0, 128)
        c9 = svadd_n_u8_x(vl128, c1, 128)

        max = HIST_count_6_sve2(ip, sourceSize, count + 64, c4, c5, c6, c7, c8, c9, max, maxCount - 64)

        if maxSymbolValue >= 160:
            ca = svadd_n_u8_x(vl128, c2, 128)
            cb = svadd_n_u8_x(vl128, c3, 128)
            cc = svadd_n_u8_x(vl128, c4, 128)
            cd = svadd_n_u8_x(vl128, c5, 128)
            ce = svadd_n_u8_x(vl128, c6, 128)
            cf = svadd_n_u8_x(vl128, c7, 128)

            max = HIST_count_6_sve2(ip, sourceSize, count + 160, ca, cb, cc, cd, ce, cf, max, maxCount - 160)
        elif maxCount > 160:
            ZSTD_memset(count + 160, 0, (maxCount - 160) * len(*count))
    elif maxCount > 64:
        ZSTD_memset(count + 64, 0, (maxCount - 64) * len(*count))

    return svmaxv_u16(vl128, max)

def HIST_count_sve2(count, maxSymbolValuePtr, source, sourceSize, check) -> "size_t":
    if sourceSize <= HIST_SVE2_MAX_CHUNK_SIZE:
        return HIST_count_sve2_chunk(count, maxSymbolValuePtr, source, sourceSize, check)

    { const BYTE* const input = source
    maxSymbolLimit = *maxSymbolValuePtr
    maxSymbolValue = maxSymbolLimit
    chunkCounts = [None] * 256  # was U32[256]
    largestCount = HIST_count_sve2_chunk(count, maxSymbolValue, input, HIST_SVE2_MAX_CHUNK_SIZE, check)
    offset = HIST_SVE2_MAX_CHUNK_SIZE
    if HIST_isError(largestCount):
        return largestCount

    # Merge each bounded histogram into U32 totals. Wrapping a present
    # symbol to zero breaks Huffman coding, and undercounting breaks RLE.
    while offset < sourceSize:
        size_t const chunkSize = min_size(sourceSize - offset, HIST_SVE2_MAX_CHUNK_SIZE)
        chunkMaxSymbol = maxSymbolLimit
        size_t const result = HIST_count_sve2_chunk(chunkCounts, chunkMaxSymbol, input + offset, chunkSize, check)
        symbol: "unsigned" = None
        if HIST_isError(result):
            return result
        if chunkMaxSymbol > maxSymbolValue:
            maxSymbolValue = chunkMaxSymbol
        for symbol in range(0, chunkMaxSymbol + 1):
            count[symbol] += chunkCounts[symbol]
            if count[symbol] > largestCount:
                largestCount = count[symbol]
        offset += chunkSize

    *maxSymbolValuePtr = maxSymbolValue
    return largestCount
# #endif

# HIST_count_parallel_wksp() :
# store histogram into 4 intermediate tables, recombined at the end.
# this design makes better use of OoO cpus,
# and is noticeably faster when some values are heavily repeated.
# But it needs some additional workspace for intermediate tables.
# `workSpace` must be a U32 table of size >= HIST_WKSP_SIZE_U32.
# @return : largest histogram frequency,
# or an error code (notably when histogram's alphabet is larger than *maxSymbolValuePtr)
UNUSED_ATTR: "static" = None
def HIST_count_parallel_wksp(count, maxSymbolValuePtr, source, sourceSize, check, workSpace) -> "size_t":
    ip = source
    const BYTE* const iend = ip+sourceSize
    size_t const countSize = (*maxSymbolValuePtr + 1) * len(*count)
    max = 0
    U32* const Counting1 = workSpace
    U32* const Counting2 = Counting1 + 256
    U32* const Counting3 = Counting2 + 256
    U32* const Counting4 = Counting3 + 256

    # safety checks
    assert(*maxSymbolValuePtr <= 255)
    if not sourceSize:
        ZSTD_memset(count, 0, countSize)
        *maxSymbolValuePtr = 0
        return 0
    ZSTD_memset(workSpace, 0, 4*256*len(unsigned))

    # by stripes of 16 bytes
    { U32 cached = MEM_read32(ip); ip += 4
    while ip < iend-15:
        c = cached; cached = MEM_read32(ip); ip += 4
        Counting1[c ]++
        Counting2[(c>>8) ]++
        Counting3[(c>>16)]++
        Counting4[ c>>24 ]++
        c = cached; cached = MEM_read32(ip); ip += 4
        Counting1[c ]++
        Counting2[(c>>8) ]++
        Counting3[(c>>16)]++
        Counting4[ c>>24 ]++
        c = cached; cached = MEM_read32(ip); ip += 4
        Counting1[c ]++
        Counting2[(c>>8) ]++
        Counting3[(c>>16)]++
        Counting4[ c>>24 ]++
        c = cached; cached = MEM_read32(ip); ip += 4
        Counting1[c ]++
        Counting2[(c>>8) ]++
        Counting3[(c>>16)]++
        Counting4[ c>>24 ]++
    ip-=4

# finish last symbols
while ip<iend:
    Counting1[*ip += 1]++

{ U32 s
for s in range(0, 256):
    Counting1[s] += Counting2[s] + Counting3[s] + Counting4[s]
    if Counting1[s] > max:
        max = Counting1[s]

{ unsigned maxSymbolValue = 255
while not Counting1[maxSymbolValue]:
    maxSymbolValue -= 1
if check and maxSymbolValue > *maxSymbolValuePtr:
    return ERROR(maxSymbolValue_tooSmall)
*maxSymbolValuePtr = maxSymbolValue
ZSTD_memmove(count, Counting1, countSize); /* in case count & Counting1 are overlapping */
return max

# HIST_countFast_wksp() :
# Same as HIST_countFast(), but using an externally provided scratch buffer.
# `workSpace` is a writable buffer which must be 4-bytes aligned,
# `workSpaceSize` must be >= HIST_WKSP_SIZE
def HIST_countFast_wksp(count, maxSymbolValuePtr, source, sourceSize, workSpace, workSpaceSize) -> "size_t":
    if sourceSize < HIST_FAST_THRESHOLD:
        /* heuristic threshold */
    return HIST_count_simple(count, maxSymbolValuePtr, source, sourceSize)
    # #if defined(ZSTD_ARCH_ARM_SVE2)
    workSpace
    workSpaceSize
    return HIST_count_sve2(count, maxSymbolValuePtr, source, sourceSize, trustInput)
    # #else
    if workSpace & 3:
        return ERROR(GENERIC)
        /* must be aligned on 4-bytes boundaries */
    if workSpaceSize < HIST_WKSP_SIZE:
        return ERROR(workSpace_tooSmall)
    return HIST_count_parallel_wksp(count, maxSymbolValuePtr, source, sourceSize, trustInput, workSpace)
    # #endif

# HIST_count_wksp() :
# Same as HIST_count(), but using an externally provided scratch buffer.
# `workSpace` size must be table of >= HIST_WKSP_SIZE_U32 unsigned
def HIST_count_wksp(count, maxSymbolValuePtr, source, sourceSize, workSpace, workSpaceSize) -> "size_t":
    # #if defined(ZSTD_ARCH_ARM_SVE2)
    if *maxSymbolValuePtr < 255:
        return HIST_count_sve2(count, maxSymbolValuePtr, source, sourceSize, checkMaxSymbolValue)
    # #else
    if workSpace & 3:
        return ERROR(GENERIC)
        /* must be aligned on 4-bytes boundaries */
    if workSpaceSize < HIST_WKSP_SIZE:
        return ERROR(workSpace_tooSmall)
    if *maxSymbolValuePtr < 255:
        return HIST_count_parallel_wksp(count, maxSymbolValuePtr, source, sourceSize, checkMaxSymbolValue, workSpace)
    # #endif
    *maxSymbolValuePtr = 255
    return HIST_countFast_wksp(count, maxSymbolValuePtr, source, sourceSize, workSpace, workSpaceSize)

# #ifndef ZSTD_NO_UNUSED_FUNCTIONS
# fast variant (unsafe : won't check if src contains values beyond count[] limit)
def HIST_countFast(count, maxSymbolValuePtr, source, sourceSize) -> "size_t":
    tmpCounters = [None] * HIST_WKSP_SIZE_U32  # was unsigned[HIST_WKSP_SIZE_U32]
    return HIST_countFast_wksp(count, maxSymbolValuePtr, source, sourceSize, tmpCounters, len(tmpCounters))

def HIST_count(count, maxSymbolValuePtr, src, srcSize) -> "size_t":
    tmpCounters = [None] * HIST_WKSP_SIZE_U32  # was unsigned[HIST_WKSP_SIZE_U32]
    return HIST_count_wksp(count, maxSymbolValuePtr, src, srcSize, tmpCounters, len(tmpCounters))
# #endif
