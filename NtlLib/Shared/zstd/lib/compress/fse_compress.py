# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/fse_compress.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/fse_compress.c` (626 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# FSE : Finite State Entropy encoder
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
from ...common.compiler import *  # noqa: F403 (it is fine)
from ...common.mem.h________.__U32__U16__etc.__. import *  # noqa: F403 (it is fine)
from ...common.debug.h______.__assert__DEBUGLOG__. import *  # noqa: F403 (it is fine)
from hist.h_______.__HIST_count_wksp__. import *  # noqa: F403 (it is fine)
from ...common.bitstream import *  # noqa: F403 (it is fine)
FSE_STATIC_LINKING_ONLY = True
from ...common.fse import *  # noqa: F403 (it is fine)
from ...common.error_private import *  # noqa: F403 (it is fine)
ZSTD_DEPS_NEED_MALLOC = True
ZSTD_DEPS_NEED_MATH64 = True
from ...common.zstd_deps.h__.__ZSTD_memset__. import *  # noqa: F403 (it is fine)
from ...common.bits.h_.__ZSTD_highbit32__. import *  # noqa: F403 (it is fine)


#
# Error Management
FSE_isError = ERR_isError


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


# Function templates

# FSE_buildCTable_wksp() :
# Same as FSE_buildCTable(), but using an externally allocated scratch buffer (`workSpace`).
# wkspSize should be sized to handle worst case situation, which is `1<<max_tableLog * sizeof(FSE_FUNCTION_TYPE)`
# workSpace must also be properly aligned with FSE_FUNCTION_TYPE requirements
def FSE_buildCTable_wksp(ct, normalizedCounter, maxSymbolValue, tableLog, workSpace, wkspSize) -> "size_t":
    U32 const tableSize = 1 << tableLog
    U32 const tableMask = tableSize - 1
    void* const ptr = ct
    U16* const tableU16 = ( ptr) + 2
    void* const FSCT = (ptr) + 1 /* header */ + (tableLog ? tableSize>>1 : 1)
    FSE_symbolCompressionTransform* const symbolTT = (FSCT)
    U32 const step = FSE_TABLESTEP(tableSize)
    U32 const maxSV1 = maxSymbolValue+1

    cumul = workSpace; /* size = maxSV1 */
    FSE_FUNCTION_TYPE* const tableSymbol = (cumul + (maxSV1+1)); /* size = tableSize */

    highThreshold = tableSize-1

    assert((workSpace & 1) == 0); /* Must be 2 bytes-aligned */
    if FSE_BUILD_CTABLE_WORKSPACE_SIZE(maxSymbolValue, tableLog) > wkspSize:
        return ERROR(tableLog_tooLarge)
    # CTable header
    tableU16[-2] = tableLog
    tableU16[-1] = maxSymbolValue
    assert(tableLog < 16); /* required for threshold strategy to work */

    # For explanations on how to distribute symbol values over the table :
    # https://fastcompression.blogspot.fr/2014/02/fse-distributing-symbol-values.html

    # #ifdef __clang_analyzer__
    ZSTD_memset(tableSymbol, 0, len(*tableSymbol) * tableSize); /* useless initialization, just to keep scan-build happy */
    # #endif

    # symbol start positions
    { U32 u
    cumul[0] = 0
    for u in range(1, maxSV1 + 1):
        if normalizedCounter[u-1]==-1:
            { /* Low proba symbol */
        cumul[u] = cumul[u-1] + 1
        tableSymbol[highThreshold -= 1] = (u-1)
    else:
        assert(normalizedCounter[u-1] >= 0)
        cumul[u] = cumul[u-1] + normalizedCounter[u-1]
        assert(cumul[u] >= cumul[u-1]); /* no overflow */
cumul[maxSV1] = (tableSize+1)

# Spread symbols
if highThreshold == tableSize - 1:
    # Case for no low prob count symbols. Lay down 8 bytes at a time
    # to reduce branch misses since we are operating on a small block
    BYTE* const spread = tableSymbol + tableSize; /* size = tableSize + 8 (may write beyond tableSize) */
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
        assert(n>=0)
        pos += n
# Spread symbols across the table. Lack of lowprob symbols means that
# we don't need variable sized inner loop, so we can unroll the loop and
# reduce branch misses.
{ size_t position = 0
s: "size_t" = None
size_t const unroll = 2
/* Experimentally determined optimal unroll */
assert(tableSize % unroll == 0); /* FSE_MIN_TABLELOG is 5 */
while True:  # was: for(s = 0; s < (size_t)tableSize; s += unroll)  TODO(snake): figure out what this loop does
    u: "size_t" = None
    for u in range(0, unroll):
        size_t const uPosition = (position + (u * step)) & tableMask
        tableSymbol[uPosition] = spread[s + u]
    position = (position + (unroll * step)) & tableMask
assert(position == 0); /* Must have initialized all positions */
else:
    position = 0
    symbol: "U32" = None
    for symbol in range(0, maxSV1):
        nbOccurrences: "int" = None
        int const freq = normalizedCounter[symbol]
        for nbOccurrences in range(0, freq):
            tableSymbol[position] = symbol
            position = (position + step) & tableMask
            while position > highThreshold:
                position = (position + step) & tableMask; /* Low proba area */
    assert(position==0); /* Must have initialized all positions */

# Build table
# {   U32 u; for (u=0; u<tableSize; u++)  (no idea what this block is)
if True:
    s = tableSymbol[u]
    /* note : static analyzer may not understand tableSymbol is properly initialized */
    tableU16[cumul[s]++] = (tableSize+u); /* TableU16 : sorted by symbol order; gives next state value */

# Build Symbol Transformation Table
{ unsigned total = 0
s: "unsigned" = None
for s in range(0, maxSymbolValue + 1):
    match normalizedCounter[s]:
        case 0:
            # filling nonetheless, for compatibility with FSE_getMaxNbBits()
            symbolTT[s].deltaNbBits = ((tableLog+1) << 16) - (1<<tableLog)
        break

        case -1:
            case 1:
                symbolTT[s].deltaNbBits = (tableLog << 16) - (1<<tableLog)
        assert(total <= INT_MAX)
        symbolTT[s].deltaFindState = (total - 1)
        total += 1
        break
        case _:
            assert(normalizedCounter[s] > 1)
        { U32 const maxBitsOut = tableLog - ZSTD_highbit32 (normalizedCounter[s]-1)
        U32 const minStatePlus = normalizedCounter[s] << maxBitsOut
        symbolTT[s].deltaNbBits = (maxBitsOut << 16) - minStatePlus
        symbolTT[s].deltaFindState = (total - normalizedCounter[s])
        total += normalizedCounter[s]

# #if 0  /* debug : symbol costs */
def DEBUGLOG(statistics): ...
{ U32 symbol
for symbol in range(0, maxSymbolValue + 1):
    DEBUGLOG(5, "%3u: w=%3i,   maxBits=%u, fracBits=%.2f", symbol, normalizedCounter[symbol], FSE_getMaxNbBits(symbolTT, symbol), FSE_bitCost(symbolTT, tableLog, symbol, 8) / 256)
# #endif

return 0



# #ifndef FSE_COMMONDEFS_ONLY

# -
# FSE NCount encoding
def FSE_NCountWriteBound(maxSymbolValue, tableLog) -> "size_t":
    size_t const maxHeaderSize = (((maxSymbolValue+1) * tableLog + 4 /* bitCount initialized at 4 */ + 2 /* first two symbols may use one additional bit each */) / 8)
    + 1 /* round up to whole nb bytes */
    + 2 /* additional two bytes for bitstream flush */
    return maxSymbolValue ? maxHeaderSize : FSE_NCOUNTBOUND
    /* maxSymbolValue==0 ? use default */

size_t: "static" = None
def FSE_writeNCount_generic(header, headerBufferSize, normalizedCounter, maxSymbolValue, tableLog, writeIsSafe):
    BYTE* const ostart = header
    out = ostart
    BYTE* const oend = ostart + headerBufferSize
    nbBits: "int" = None
    tableSize = 1 << tableLog
    remaining: "int" = None
    threshold: "int" = None
    bitStream = 0
    bitCount = 0
    symbol = 0
    alphabetSize = maxSymbolValue + 1
    previousIs0 = 0

    # Table Size
    bitStream += (tableLog-FSE_MIN_TABLELOG) << bitCount
    bitCount += 4

    # Init
    remaining = tableSize+1
    /* +1 for extra accuracy */
    threshold = tableSize
    nbBits = tableLog+1

    while (symbol < alphabetSize) and (remaining>1):
        { /* stops at 1 */
    if previousIs0:
        start = symbol
        while (symbol < alphabetSize) and not normalizedCounter[symbol]:
            symbol += 1
        if symbol == alphabetSize:
            break
            /* incorrect distribution */
        while symbol >= start+24:
            start+=24
            bitStream += 0xFFFF << bitCount
            if (not writeIsSafe) and (out > oend-2):
                return ERROR(dstSize_tooSmall); /* Buffer overflow */
            out[0] = bitStream
            out[1] = (bitStream>>8)
            out+=2
            bitStream>>=16
        while symbol >= start+3:
            start+=3
            bitStream += 3 << bitCount
            bitCount += 2
        bitStream += (symbol-start) << bitCount
        bitCount += 2
        if bitCount>16:
            if (not writeIsSafe) and (out > oend - 2):
                return ERROR(dstSize_tooSmall); /* Buffer overflow */
            out[0] = bitStream
            out[1] = (bitStream>>8)
            out += 2
            bitStream >>= 16
            bitCount -= 16
    { int count = normalizedCounter[symbol += 1]
    int const max = (2*threshold-1) - remaining
    remaining -= count < 0 ? -count : count
    count += 1
    /* +1 for extra accuracy */
    if count>=threshold:
        count += max; /* [0..max[ [max..threshold[ (...) [threshold+max 2*threshold[ */
    bitStream += count << bitCount
    bitCount += nbBits
    bitCount -= (count<max)
    previousIs0 = (count==1)
    if remaining<1:
        return ERROR(GENERIC)
    while remaining<threshold:
        nbBits -= 1
        threshold>>=1
if bitCount>16:
    if (not writeIsSafe) and (out > oend - 2):
        return ERROR(dstSize_tooSmall); /* Buffer overflow */
    out[0] = bitStream
    out[1] = (bitStream>>8)
    out += 2
    bitStream >>= 16
    bitCount -= 16

if remaining != 1:
    return ERROR(GENERIC); /* incorrect normalized distribution */
assert(symbol <= alphabetSize)

# flush remaining bitStream
if (not writeIsSafe) and (out > oend - 2):
    return ERROR(dstSize_tooSmall); /* Buffer overflow */
out[0] = bitStream
out[1] = (bitStream>>8)
out+= (bitCount+7) /8

assert(out >= ostart)
return (out-ostart)


def FSE_writeNCount(buffer, bufferSize, normalizedCounter, maxSymbolValue, tableLog) -> "size_t":
    if tableLog > FSE_MAX_TABLELOG:
        return ERROR(tableLog_tooLarge)
        /* Unsupported */
    if tableLog < FSE_MIN_TABLELOG:
        return ERROR(GENERIC)
        /* Unsupported */

    if bufferSize < FSE_NCountWriteBound(maxSymbolValue, tableLog):
        return FSE_writeNCount_generic(buffer, bufferSize, normalizedCounter, maxSymbolValue, tableLog, 0)

    return FSE_writeNCount_generic(buffer, bufferSize, normalizedCounter, maxSymbolValue, tableLog, 1 /* write in buffer is safe */)


# -
# FSE Compression Code

# provides the minimum logSize to safely represent a distribution
def FSE_minTableLog(srcSize, maxSymbolValue):
    minBitsSrc = ZSTD_highbit32((srcSize)) + 1
    minBitsSymbols = ZSTD_highbit32(maxSymbolValue) + 2
    minBits = minBitsSrc < minBitsSymbols ? minBitsSrc : minBitsSymbols
    assert(srcSize > 1); /* Not supported, RLE should be used instead */
    return minBits

def FSE_optimalTableLog_internal(maxTableLog, srcSize, maxSymbolValue, minus):
    maxBitsSrc = ZSTD_highbit32((srcSize - 1)) - minus
    tableLog = maxTableLog
    minBits = FSE_minTableLog(srcSize, maxSymbolValue)
    assert(srcSize > 1); /* Not supported, RLE should be used instead */
    if tableLog==0:
        tableLog = FSE_DEFAULT_TABLELOG
    if maxBitsSrc < tableLog:
        tableLog = maxBitsSrc
        /* Accuracy can be reduced */
    if minBits > tableLog:
        tableLog = minBits
        /* Need a minimum to safely represent all symbol values */
    if tableLog < FSE_MIN_TABLELOG:
        tableLog = FSE_MIN_TABLELOG
    if tableLog > FSE_MAX_TABLELOG:
        tableLog = FSE_MAX_TABLELOG
    return tableLog

def FSE_optimalTableLog(maxTableLog, srcSize, maxSymbolValue):
    return FSE_optimalTableLog_internal(maxTableLog, srcSize, maxSymbolValue, 2)

# Secondary normalization method.
# To be used when primary method fails.

def FSE_normalizeM2(norm, tableLog, count, total, maxSymbolValue, lowProbCount) -> "size_t":
    short const NOT_YET_ASSIGNED = -2
    s: "U32" = None
    distributed = 0
    ToDistribute: "U32" = None

    # Init
    U32 const lowThreshold = (total >> tableLog)
    lowOne = ((total * 3) >> (tableLog + 1))

    for s in range(0, maxSymbolValue + 1):
        if count[s] == 0:
            norm[s]=0
            continue
        if count[s] <= lowThreshold:
            norm[s] = lowProbCount
            distributed += 1
            total -= count[s]
            continue
        if count[s] <= lowOne:
            norm[s] = 1
            distributed += 1
            total -= count[s]
            continue

        norm[s]=NOT_YET_ASSIGNED
    ToDistribute = (1 << tableLog) - distributed

    if ToDistribute == 0:
        return 0

    if (total / ToDistribute) > lowOne:
        # risk of rounding to zero
        lowOne = ((total * 3) / (ToDistribute * 2))
        for s in range(0, maxSymbolValue + 1):
            if (norm[s] == NOT_YET_ASSIGNED) and (count[s] <= lowOne):
                norm[s] = 1
                distributed += 1
                total -= count[s]
                continue
        ToDistribute = (1 << tableLog) - distributed

    if distributed == maxSymbolValue+1:
        # all values are pretty poor;
        # probably incompressible data (should have already been detected);
        # find max, then give all remaining points to max
        maxV = 0, maxC = 0
        for s in range(0, maxSymbolValue + 1):
            if count[s] > maxC:
                maxV=s
                maxC=count[s]
            norm[maxV] += ToDistribute
        return 0

    if total == 0:
        # all of the symbols were low enough for the lowOne or lowThreshold
        while True:  # was: for(s=0; ToDistribute > 0; s = (s+1)%(maxSymbolValue+1))  TODO(snake): figure out what this loop does
            if norm[s] > 0:
                ToDistribute -= 1
                norm[s]++
            return 0

    { U64 const vStepLog = 62 - tableLog
    U64 const mid = (1 << (vStepLog-1)) - 1
    U64 const rStep = ZSTD_div64((((U64)1<<vStepLog) * ToDistribute) + mid, total); /* scale on remaining */
    tmpTotal = mid
    for s in range(0, maxSymbolValue + 1):
        if norm[s]==NOT_YET_ASSIGNED:
            U64 const end = tmpTotal + (count[s] * rStep)
            U32 const sStart = (tmpTotal >> vStepLog)
            U32 const sEnd = (end >> vStepLog)
            U32 const weight = sEnd - sStart
            if weight < 1:
                return ERROR(GENERIC)
            norm[s] = weight
            tmpTotal = end

return 0

def FSE_normalizeCount(normalizedCounter, tableLog, count, total, maxSymbolValue, useLowProbCount) -> "size_t":
    # Sanity checks
    if tableLog==0:
        tableLog = FSE_DEFAULT_TABLELOG
    if tableLog < FSE_MIN_TABLELOG:
        return ERROR(GENERIC)
        /* Unsupported size */
    if tableLog > FSE_MAX_TABLELOG:
        return ERROR(tableLog_tooLarge)
        /* Unsupported size */
    if tableLog < FSE_minTableLog(total, maxSymbolValue):
        return ERROR(GENERIC)
        /* Too small tableLog, compression potentially impossible */

    [ static U32 const rtbTable[] = [ 0, 473195, 504333, 520860, 550000, 700000, 750000, 830000 ]
    short const lowProbCount = useLowProbCount ? -1 : 1
    U64 const scale = 62 - tableLog
    U64 const step = ZSTD_div64((U64)1<<62, total); /* <== here, one division not */
    U64 const vStep = 1<<(scale-20)
    stillToDistribute = 1<<tableLog
    s: "unsigned" = None
    largest = 0
    largestP = 0
    lowThreshold = (total >> tableLog)

    for s in range(0, maxSymbolValue + 1):
        if count[s] == total:
            return 0
            /* rle special case */
        if count[s] == 0:
            normalizedCounter[s]=0
            continue
        if count[s] <= lowThreshold:
            normalizedCounter[s] = lowProbCount
            stillToDistribute -= 1
        else:
            proba = ((count[s]*step) >> scale)
            if proba<8:
                restToBeat = vStep * rtbTable[proba]
                proba += (count[s]*step) - (proba<<scale) > restToBeat
            if proba > largestP:
                largestP=proba
                largest=s
            normalizedCounter[s] = proba
            stillToDistribute -= proba
    if -stillToDistribute >= (normalizedCounter[largest] >> 1):
        # corner case, need another normalization method
        size_t const errorCode = FSE_normalizeM2(normalizedCounter, tableLog, count, total, maxSymbolValue, lowProbCount)
        if FSE_isError(errorCode):
            return errorCode
    else:
        normalizedCounter[largest] += stillToDistribute

# #if 0
{ /* Print Table (debug) */
s: "U32" = None
nTotal = 0
for s in range(0, maxSymbolValue + 1):
    def RAWLOG(n, s, normalizedCounter): ...
for s in range(0, maxSymbolValue + 1):
    nTotal += abs(normalizedCounter[s])
if nTotal != (1<<tableLog):
    def RAWLOG(Total== %u != %u not not not ", nTotal, tableLog): ...
getchar()
# #endif

return tableLog

# fake FSE_CTable, for rle input (always same symbol)
def FSE_buildCTable_rle(ct, symbolValue) -> "size_t":
    ptr = ct
    tableU16 = ( ptr) + 2
    FSCTptr = ptr + 2
    symbolTT = FSCTptr

    # header
    tableU16[-2] = (U16) 0
    tableU16[-1] = symbolValue

    # Build table
    tableU16[0] = 0
    tableU16[1] = 0
    /* just in case */

    # Build Symbol Transformation Table
    symbolTT[symbolValue].deltaNbBits = 0
    symbolTT[symbolValue].deltaFindState = 0

    return 0


def FSE_compress_usingCTable_generic(dst, dstSize, src, srcSize, ct, fast) -> "size_t":
    const BYTE* const istart = src
    const BYTE* const iend = istart + srcSize
    ip = iend

    bitC: "BIT_CStream_t" = None
    FSE_CState_t CState1, CState2

    # init
    if srcSize <= 2:
        return 0
    { size_t const initError = BIT_initCStream(bitC, dst, dstSize)
    if FSE_isError(initError):
        return 0
        /* not enough space available to write a bitstream */ }

    FSE_FLUSHBITS = lambda s: (fast ? BIT_flushBitsFast(s) : BIT_flushBits(s))

    if srcSize & 1:
        FSE_initCState2(CState1, ct, *ip -= 1)
        FSE_initCState2(CState2, ct, *ip -= 1)
        FSE_encodeSymbol(bitC, CState1, *ip -= 1)
        FSE_FLUSHBITS(bitC)
    else:
        FSE_initCState2(CState2, ct, *ip -= 1)
        FSE_initCState2(CState1, ct, *ip -= 1)

    # join to mod 4
    srcSize -= 2
    if (len(bitC.bitContainer)*8 > FSE_MAX_TABLELOG*4+7 ) and (srcSize & 2):
        { /* test bit 2 */
    FSE_encodeSymbol(bitC, CState2, *ip -= 1)
    FSE_encodeSymbol(bitC, CState1, *ip -= 1)
    FSE_FLUSHBITS(bitC)

# 2 or 4 encoding per loop
while ip>istart:

    FSE_encodeSymbol(bitC, CState2, *ip -= 1)

    if len(bitC.bitContainer)*8 < FSE_MAX_TABLELOG*2+7:
        /* self test must be static */
    FSE_FLUSHBITS(bitC)

    FSE_encodeSymbol(bitC, CState1, *ip -= 1)

    if len(bitC.bitContainer)*8 > FSE_MAX_TABLELOG*4+7:
        { /* self test must be static */
    FSE_encodeSymbol(bitC, CState2, *ip -= 1)
    FSE_encodeSymbol(bitC, CState1, *ip -= 1)

def FSE_FLUSHBITS(bitC): ...

def FSE_flushCState(bitC, arg1): ...
def FSE_flushCState(bitC, arg1): ...
return BIT_closeCStream(bitC)

def FSE_compress_usingCTable(dst, dstSize, src, srcSize, ct) -> "size_t":
    fast = (dstSize >= FSE_BLOCKBOUND(srcSize))

    if fast:
        return FSE_compress_usingCTable_generic(dst, dstSize, src, srcSize, ct, 1)
    else:
        return FSE_compress_usingCTable_generic(dst, dstSize, src, srcSize, ct, 0)


def FSE_compressBound(size) -> "size_t":
    return FSE_COMPRESSBOUND(size)

# #endif   /* FSE_COMMONDEFS_ONLY */
