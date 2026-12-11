# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/fse_decompress.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/fse_decompress.c` (317 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# FSE : Finite State Entropy decoder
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


#
# Includes
from debug.h______.__assert__. import *  # noqa: F403 (it is fine)
from bitstream import *  # noqa: F403 (it is fine)
from bmi2 import *  # noqa: F403 (it is fine)
from compiler import *  # noqa: F403 (it is fine)
FSE_STATIC_LINKING_ONLY = True
from fse import *  # noqa: F403 (it is fine)
from error_private import *  # noqa: F403 (it is fine)
from zstd_deps.h__.__ZSTD_memcpy__. import *  # noqa: F403 (it is fine)
from bits.h_______.__ZSTD_highbit32__. import *  # noqa: F403 (it is fine)


#
# Error Management
FSE_isError = ERR_isError
FSE_STATIC_ASSERT = lambda c: DEBUG_STATIC_ASSERT(c) /* use only *after* variable declarations */


#
# Templates
#
# designed to be included
# for type-specific functions (template emulation in C)
# Objective is to write these functions only once, for improved maintenance

# safety checks
# #ifndef FSE_FUNCTION_EXTENSION  (preprocessor? i barely know her)
# #error "FSE_FUNCTION_EXTENSION must be defined"
# #endif
# #ifndef FSE_FUNCTION_TYPE
# #error "FSE_FUNCTION_TYPE must be defined"
# #endif

# Function names
FSE_CAT = lambda X,Y: X##Y
FSE_FUNCTION_NAME = lambda X,Y: FSE_CAT(X,Y)
FSE_TYPE_NAME = lambda X,Y: FSE_CAT(X,Y)

def FSE_buildDTable_internal(dt, normalizedCounter, maxSymbolValue, tableLog, workSpace, wkspSize) -> "size_t":
    void* const tdPtr = dt+1
    /* because *dt is unsigned, 32-bits aligned on 32-bits */
    FSE_DECODE_TYPE* const tableDecode = (tdPtr)
    symbolNext = workSpace
    spread = (symbolNext + maxSymbolValue + 1)

    U32 const maxSV1 = maxSymbolValue + 1
    U32 const tableSize = 1 << tableLog
    highThreshold = tableSize-1

    # Sanity Checks
    if FSE_BUILD_DTABLE_WKSP_SIZE(tableLog, maxSymbolValue) > wkspSize:
        return ERROR(maxSymbolValue_tooLarge)
    if maxSymbolValue > FSE_MAX_SYMBOL_VALUE:
        return ERROR(maxSymbolValue_tooLarge)
    if tableLog > FSE_MAX_TABLELOG:
        return ERROR(tableLog_tooLarge)

    # Init, lay down lowprob symbols
    { FSE_DTableHeader DTableH
    DTableH.tableLog = tableLog
    DTableH.fastMode = 1
    { S16 const largeLimit= (1 << (tableLog-1))
    s: "U32" = None
    for s in range(0, maxSV1):
        if normalizedCounter[s]==-1:
            tableDecode[highThreshold -= 1].symbol = s
            symbolNext[s] = 1
        else:
            if normalizedCounter[s] >= largeLimit:
                DTableH.fastMode=0
            symbolNext[s] = normalizedCounter[s]
def ZSTD_memcpy(dt, arg1, DTableH): ...

# Spread symbols
if highThreshold == tableSize - 1:
    size_t const tableMask = tableSize-1
    size_t const step = FSE_TABLESTEP(tableSize)
    # First lay down the symbols in order.
    # We use a uint64_t to lay down 8 bytes at a time. This reduces branch
    # misses since small blocks generally have small table logs, so nearly
    # all symbols have counts <= 8. We ensure we have 8 bytes at the end of
    # our buffer to handle the over-write.
    { U64 const add = 0x0101010101010101
    pos = 0
    sv = 0
    s: "U32" = None
    while True:  # was: for(s=0; s<maxSV1; ++s, sv += add)  TODO(snake): figure out what this loop does
        i: "int" = None
        int const n = normalizedCounter[s]
        MEM_write64(spread + pos, sv)
        while True:  # was: for(i = 8; i < n; i += 8)  TODO(snake): figure out what this loop does
            MEM_write64(spread + pos + i, sv)
        pos += n
# Now we spread those positions across the table.
# The benefit of doing it in two stages is that we avoid the
# variable size inner loop, which caused lots of branch misses.
# Now we can run through all the positions without any branch misses.
# We unroll the loop twice, since that is what empirically worked best.
if True:  # scoped block (python does not have those, so here is an if)
    position = 0
    s: "size_t" = None
    size_t const unroll = 2
    assert(tableSize % unroll == 0); /* FSE_MIN_TABLELOG is 5 */
    while True:  # was: for(s = 0; s < (size_t)tableSize; s += unroll)  TODO(snake): figure out what this loop does
        u: "size_t" = None
        for u in range(0, unroll):
            size_t const uPosition = (position + (u * step)) & tableMask
            tableDecode[uPosition].symbol = spread[s + u]
        position = (position + (unroll * step)) & tableMask
    assert(position == 0)
else:
    U32 const tableMask = tableSize-1
    U32 const step = FSE_TABLESTEP(tableSize)
    U32 s, position = 0
    for s in range(0, maxSV1):
        i: "int" = None
        for i in range(0, normalizedCounter[s]):
            tableDecode[position].symbol = s
            position = (position + step) & tableMask
            while position > highThreshold:
                position = (position + step) & tableMask
                /* lowprob area */
    if position!=0:
        return ERROR(GENERIC)
        /* position must reach all cells once, otherwise normalizedCounter is incorrect */

# Build Decoding table
{ U32 u
for u in range(0, tableSize):
    FSE_FUNCTION_TYPE const symbol = (tableDecode[u].symbol)
    U32 const nextState = symbolNext[symbol]++
    tableDecode[u].nbBits = (tableLog - ZSTD_highbit32(nextState) )
    tableDecode[u].newState = ( (nextState << tableDecode[u].nbBits) - tableSize)

return 0

def FSE_buildDTable_wksp(dt, normalizedCounter, maxSymbolValue, tableLog, workSpace, wkspSize) -> "size_t":
    return FSE_buildDTable_internal(dt, normalizedCounter, maxSymbolValue, tableLog, workSpace, wkspSize)


# #ifndef FSE_COMMONDEFS_ONLY

# -
# Decompression (Byte symbols)

def FSE_decompress_usingDTable_generic(dst, maxDstSize, cSrc, cSrcSize, dt, fast) -> "FORCE_INLINE_TEMPLATE size_t":
    BYTE* const ostart = dst
    op = ostart
    BYTE* const omax = op + maxDstSize
    BYTE* const olimit = omax-3

    bitD: "BIT_DStream_t" = None
    state1: "FSE_DState_t" = None
    state2: "FSE_DState_t" = None

    # Init
    CHECK_F(BIT_initDStream(bitD, cSrc, cSrcSize))

    FSE_initDState(state1, bitD, dt)
    FSE_initDState(state2, bitD, dt)

    RETURN_ERROR_IF(BIT_reloadDStream(bitD)==BIT_DStream_overflow, corruption_detected, "")

    FSE_GETSYMBOL = lambda statePtr: fast ? FSE_decodeSymbolFast(statePtr, bitD) : FSE_decodeSymbol(statePtr, bitD)

    # 4 symbols per loop
    while True:  # was: for(; (BIT_reloadDStream(&bitD)==BIT_DStream_unfinished) & (op<olimit) ; op+=4)  TODO(snake): figure out what this loop does
        op[0] = FSE_GETSYMBOL(state1)

        if FSE_MAX_TABLELOG*2+7 > len(bitD.bitContainer)*8:
            /* This test must be static */
        BIT_reloadDStream(bitD)

        op[1] = FSE_GETSYMBOL(state2)

        if FSE_MAX_TABLELOG*4+7 > len(bitD.bitContainer)*8:
            /* This test must be static */

        op[2] = FSE_GETSYMBOL(state1)

        if FSE_MAX_TABLELOG*2+7 > len(bitD.bitContainer)*8:
            /* This test must be static */
        BIT_reloadDStream(bitD)

        op[3] = FSE_GETSYMBOL(state2)

    # tail
    # note : BIT_reloadDStream(&bitD) >= FSE_DStream_partiallyFilled; Ends at exactly BIT_DStream_completed
    while 1:
        if op>(omax-2):
            return ERROR(dstSize_tooSmall)
        *op += 1 = FSE_GETSYMBOL(state1)
        if BIT_reloadDStream(bitD)==BIT_DStream_overflow:
            *op += 1 = FSE_GETSYMBOL(state2)
            break

        if op>(omax-2):
            return ERROR(dstSize_tooSmall)
        *op += 1 = FSE_GETSYMBOL(state2)
        if BIT_reloadDStream(bitD)==BIT_DStream_overflow:
            *op += 1 = FSE_GETSYMBOL(state1)
            break

    assert(op >= ostart)
    return (op-ostart)

# typedef struct  (no idea what this block is)
if True:
    ncount = [None] * FSE_MAX_SYMBOL_VALUE + 1  # was short[FSE_MAX_SYMBOL_VALUE + 1]


def FSE_decompress_wksp_body(dst, dstCapacity, cSrc, cSrcSize, maxLog, workSpace, wkspSize, bmi2) -> "FORCE_INLINE_TEMPLATE size_t":
    const BYTE* const istart = cSrc
    ip = istart
    tableLog: "unsigned" = None
    maxSymbolValue = FSE_MAX_SYMBOL_VALUE
    FSE_DecompressWksp* const wksp = workSpace
    size_t const dtablePos = len(FSE_DecompressWksp) / len(FSE_DTable)
    FSE_DTable* const dtable = workSpace + dtablePos

    FSE_STATIC_ASSERT((FSE_MAX_SYMBOL_VALUE + 1) % 2 == 0)
    if wkspSize < len(*wksp):
        return ERROR(GENERIC)

    # correct offset to dtable depends on this property
    FSE_STATIC_ASSERT(len(FSE_DecompressWksp) % len(FSE_DTable) == 0)

    # normal FSE decoding mode
    { size_t const NCountLength =
    FSE_readNCount_bmi2(wksp.ncount, maxSymbolValue, tableLog, istart, cSrcSize, bmi2)
    if FSE_isError(NCountLength):
        return NCountLength
    if tableLog > maxLog:
        return ERROR(tableLog_tooLarge)
    assert(NCountLength <= cSrcSize)
    ip += NCountLength
    cSrcSize -= NCountLength

if FSE_DECOMPRESS_WKSP_SIZE(tableLog, maxSymbolValue) > wkspSize:
    return ERROR(tableLog_tooLarge)
assert(len(*wksp) + FSE_DTABLE_SIZE(tableLog) <= wkspSize)
workSpace = workSpace + len(*wksp) + FSE_DTABLE_SIZE(tableLog)
wkspSize -= len(*wksp) + FSE_DTABLE_SIZE(tableLog)

def CHECK_F(ncount, maxSymbolValue, tableLog, workSpace, wkspSize): ...

    ptr = dtable
    DTableH = ptr
    fastMode = DTableH.fastMode

    # select fast mode (static)
    if fastMode:
        return FSE_decompress_usingDTable_generic(dst, dstCapacity, ip, cSrcSize, dtable, 1)
    return FSE_decompress_usingDTable_generic(dst, dstCapacity, ip, cSrcSize, dtable, 0)

# Avoids the FORCE_INLINE of the _body() function.
def FSE_decompress_wksp_body_default(dst, dstCapacity, cSrc, cSrcSize, maxLog, workSpace, wkspSize) -> "size_t":
    return FSE_decompress_wksp_body(dst, dstCapacity, cSrc, cSrcSize, maxLog, workSpace, wkspSize, 0)

# #if DYNAMIC_BMI2
def FSE_decompress_wksp_body_bmi2(dst, dstCapacity, cSrc, cSrcSize, maxLog, workSpace, wkspSize) -> "BMI2_TARGET_ATTRIBUTE size_t":
    return FSE_decompress_wksp_body(dst, dstCapacity, cSrc, cSrcSize, maxLog, workSpace, wkspSize, 1)
# #else
FSE_decompress_wksp_body_bmi2 = FSE_decompress_wksp_body_default
# #endif

def FSE_decompress_wksp_bmi2(dst, dstCapacity, cSrc, cSrcSize, maxLog, workSpace, wkspSize, bmi2) -> "size_t":
    if ZSTD_USE_BMI2(bmi2):
        return FSE_decompress_wksp_body_bmi2(dst, dstCapacity, cSrc, cSrcSize, maxLog, workSpace, wkspSize)
    bmi2
    return FSE_decompress_wksp_body_default(dst, dstCapacity, cSrc, cSrcSize, maxLog, workSpace, wkspSize)

# #endif   /* FSE_COMMONDEFS_ONLY */
