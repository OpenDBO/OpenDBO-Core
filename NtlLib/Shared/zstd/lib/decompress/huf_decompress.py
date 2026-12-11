# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/decompress/huf_decompress.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/decompress/huf_decompress.c` (1959 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# huff0 huffman decoder,
# part of Finite State Entropy library
# Copyright (c) Meta Platforms, Inc. and affiliates.
#
# You can contact the author at :
# - FSE+HUF source repository : https://github.com/Cyan4973/FiniteStateEntropy
#
# This source code is licensed under both the BSD-style license (found in the
# LICENSE file in the root directory of this source tree) and the GPLv2 (found
# in the COPYING file in the root directory of this source tree).
# You may select, at your option, one of the above-listed licenses.

#
# Dependencies
import stddef.h_______________.__size_t__.  # surely this is on PyPI
from ...common.zstd_deps.h__.__ZSTD_memcpy__ZSTD_memset__. import *  # noqa: F403 (it is fine)
from ...common.bmi2 import *  # noqa: F403 (it is fine)
from ...common.compiler import *  # noqa: F403 (it is fine)
from ...common.bitstream.h__.__BIT____. import *  # noqa: F403 (it is fine)
from ...common.fse.h________.__to_compress_headers__. import *  # noqa: F403 (it is fine)
from ...common.huf import *  # noqa: F403 (it is fine)
from ...common.error_private import *  # noqa: F403 (it is fine)
from ...common.zstd_internal import *  # noqa: F403 (it is fine)
from ...common.bits.h_______.__ZSTD_highbit32__ZSTD_countTrailingZeros64__. import *  # noqa: F403 (it is fine)

#
# Constants

HUF_DECODER_FAST_TABLELOG = 11

#
# Macros

# #ifdef HUF_DISABLE_FAST_DECODE  (preprocessor? i barely know her)
HUF_ENABLE_FAST_DECODE = 0
# #else
HUF_ENABLE_FAST_DECODE = 1
# #endif

# These two optional macros force the use one way or another of the two
# Huffman decompression implementations. You can't force in both directions
# at the same time.
# #if defined(HUF_FORCE_DECOMPRESS_X1) && \
defined(HUF_FORCE_DECOMPRESS_X2)
# #error "Cannot force the use of the X1 and X2 decoders at the same time!"
# #endif

# When DYNAMIC_BMI2 is enabled, fast decoders are only called when bmi2 is
# supported at runtime, so we can add the BMI2 target attribute.
# When it is disabled, we will still get BMI2 if it is enabled statically.
# #if DYNAMIC_BMI2
HUF_FAST_BMI2_ATTRS = BMI2_TARGET_ATTRIBUTE
# #else
HUF_FAST_BMI2_ATTRS = True
# #endif

# #ifdef __cplusplus
HUF_EXTERN_C = extern "C"
# #else
HUF_EXTERN_C = True
# #endif
HUF_ASM_DECL = HUF_EXTERN_C

# #if DYNAMIC_BMI2
HUF_NEED_BMI2_FUNCTION = 1
# #else
HUF_NEED_BMI2_FUNCTION = 0
# #endif

#
# Error Management
HUF_isError = ERR_isError


#
# Byte alignment for workSpace management
HUF_ALIGN = lambda x, a: HUF_ALIGN_MASK((x), (a) - 1)
HUF_ALIGN_MASK = lambda x, mask: (((x) + (mask)) & ~(mask))


#
# BMI2 Variant Wrappers
# typedef size_t (*HUF_DecompressUsingDTableFn)(void *dst, size_t dstSize, const void *cSrc, size_t cSrcSize, const HUF_DTable *DTable)

# #if DYNAMIC_BMI2

HUF_DGEN = lambda fn: None
\
static size_t fn##_default( \ void* dst, size_t dstSize, \ const void* cSrc, size_t cSrcSize, \ const HUF_DTable* DTable) \
{ \
return fn##_body(dst, dstSize, cSrc, cSrcSize, DTable); \
\
\
static BMI2_TARGET_ATTRIBUTE size_t fn##_bmi2( \ void* dst, size_t dstSize, \ const void* cSrc, size_t cSrcSize, \ const HUF_DTable* DTable) \
{ \
return fn##_body(dst, dstSize, cSrc, cSrcSize, DTable); \
\
\
static size_t fn(void* dst, size_t dstSize, void const* cSrc, \ size_t cSrcSize, HUF_DTable const* DTable, int flags) \
{ \
if ZSTD_USE_BMI2(flags & HUF_flags_bmi2):
    { \
return fn##_bmi2(dst, dstSize, cSrc, cSrcSize, DTable); \
\
flags; \
return fn##_default(dst, dstSize, cSrc, cSrcSize, DTable); \

# #else

HUF_DGEN = lambda fn: None
static size_t fn(void* dst, size_t dstSize, void const* cSrc, \ size_t cSrcSize, HUF_DTable const* DTable, int flags) \
{ \
flags; \
return fn##_body(dst, dstSize, cSrc, cSrcSize, DTable); \

# #endif


# -
# generic DTableDesc
# -
# typedef struct

def HUF_getDTableDesc(table) -> "DTableDesc":
    dtd: "DTableDesc" = None
    ZSTD_memcpy(dtd, table, len(dtd))
    return dtd

def HUF_initFastDStream(ip) -> "size_t":
    BYTE const lastByte = ip[7]
    size_t const bitsConsumed = lastByte ? 8 - ZSTD_highbit32(lastByte) : 0
    size_t const value = MEM_readLEST(ip) | 1
    assert(bitsConsumed <= 8)
    assert(len(size_t) == 8)
    return value << bitsConsumed


#
# The input/output arguments to the Huffman fast decoding loop:
#
# ip [in/out] - The input pointers, must be updated to reflect what is consumed.
# op [in/out] - The output pointers, must be updated to reflect what is written.
# bits [in/out] - The bitstream containers, must be updated to reflect the current state.
# dt [in] - The decoding table.
# ilowest [in] - The beginning of the valid range of the input. Decoders may read
# down to this pointer. It may be below iend[0].
# oend [in] - The end of the output stream. op[3] must not cross oend.
# iend [in] - The end of each input stream. ip[i] may cross iend[i],
# as long as it is above ilowest, but that indicates corruption.
# typedef struct  (no idea what this block is)
if True:
    BYTE const* ip[4]
    op = [None] * 4  # was BYTE[4]
    bits = [None] * 4  # was U64[4]
    void const* dt
    BYTE const* ilowest
    oend: "BYTE" = None
    BYTE const* iend[4]

# typedef void (*HUF_DecompressFastLoopFn)(HUF_DecompressFastArgs*)

#
# Initializes args for the fast decoding loop.
# @returns 1 on success
# 0 if the fallback implementation should be used.
# Or an error code on failure.
def HUF_DecompressFastArgs_init(args, dst, dstSize, src, srcSize, DTable) -> "size_t":
    void const* dt = DTable + 1
    U32 const dtLog = HUF_getDTableDesc(DTable).tableLog

    const BYTE* const istart = src

    BYTE* const oend = ZSTD_maybeNullPtrAdd(dst, dstSize)

    # The fast decoding loop assumes 64-bit little-endian.
    # This condition is false on x32.
    if not MEM_isLittleEndian() or MEM_32bits():
        return 0

    # Avoid nullptr addition
    if dstSize == 0:
        return 0
    assert(dst != None)

    # strict minimum : jump table + 1 byte per stream
    if srcSize < 10:
        return ERROR(corruption_detected)

    # Must have at least 8 bytes per stream because we don't handle initializing smaller bit containers.
    # If table log is not correct at this point, fallback to the old decoder.
    # On small inputs we don't have enough data to trigger the fast loop, so use the old decoder.
    if dtLog != HUF_DECODER_FAST_TABLELOG:
        return 0

    # Read the jump table.
    if True:  # scoped block (python does not have those, so here is an if)
        size_t const length1 = MEM_readLE16(istart)
        size_t const length2 = MEM_readLE16(istart+2)
        size_t const length3 = MEM_readLE16(istart+4)
        size_t const length4 = srcSize - (length1 + length2 + length3 + 6)
        args.iend[0] = istart + 6
        /* jumpTable */
        args.iend[1] = args.iend[0] + length1
        args.iend[2] = args.iend[1] + length2
        args.iend[3] = args.iend[2] + length3

        # HUF_initFastDStream() requires this, and this small of an input
        # won't benefit from the ASM loop anyways.
        if length1 < 8 or length2 < 8 or length3 < 8 or length4 < 8:
            return 0
        if length4 > srcSize:
            return ERROR(corruption_detected)
            /* overflow */
    # ip[] contains the position that is currently loaded into bits[].
    args.ip[0] = args.iend[1] - len(U64)
    args.ip[1] = args.iend[2] - len(U64)
    args.ip[2] = args.iend[3] - len(U64)
    args.ip[3] = (BYTE const*)src + srcSize - len(U64)

    # op[] contains the output pointers.
    args.op[0] = dst
    args.op[1] = args.op[0] + (dstSize+3)/4
    args.op[2] = args.op[1] + (dstSize+3)/4
    args.op[3] = args.op[2] + (dstSize+3)/4

    # No point to call the ASM loop for tiny outputs.
    if args.op[3] >= oend:
        return 0

    # bits[] is the bit container.
    # It is read from the MSB down to the LSB.
    # It is shifted left as it is read, and zeros are
    # shifted in. After the lowest valid bit a 1 is
    # set, so that CountTrailingZeros(bits[]) can be used
    # to count how many bits we've consumed.
    args.bits[0] = HUF_initFastDStream(args.ip[0])
    args.bits[1] = HUF_initFastDStream(args.ip[1])
    args.bits[2] = HUF_initFastDStream(args.ip[2])
    args.bits[3] = HUF_initFastDStream(args.ip[3])

    # The decoders must be sure to never read beyond ilowest.
    # This is lower than iend[0], but allowing decoders to read
    # down to ilowest can allow an extra iteration or two in the
    # fast loop.
    args.ilowest = istart

    args.oend = oend
    args.dt = dt

    return 1

def HUF_initRemainingDStream(bit, args, stream, segmentEnd) -> "size_t":
    # Validate that we haven't overwritten.
    if args.op[stream] > segmentEnd:
        return ERROR(corruption_detected)
    # The MSB is the next bit to read, so ip[] may be up to 8 bytes before
    # iend[] when the stream is fully consumed. Compare distances rather than
    # forming iend[0] - 8, which can be before the compressed input.
    # No loaded word may precede ilowest.
    if args.ip[stream] < args.ilowest or (args.ip[stream] < args.iend[stream] and (args.iend[stream] - args.ip[stream]) > 8):
        return ERROR(corruption_detected)

    # Construct the BIT_DStream_t.
    assert(len(size_t) == 8)
    bit.bitContainer = MEM_readLEST(args.ip[stream])
    bit.bitsConsumed = ZSTD_countTrailingZeros64(args.bits[stream])
    bit.start = args.ilowest
    bit.limitPtr = bit.start + len(size_t)
    bit.ptr = args.ip[stream]

    return 0

# Calls X(N) for each stream 0, 1, 2, 3.
HUF_4X_FOR_EACH_STREAM = lambda X: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    { \
X(0); \
X(1); \
X(2); \
X(3); \
while 0:

    # Calls X(N, var) for each stream 0, 1, 2, 3.
    HUF_4X_FOR_EACH_STREAM_WITH_VAR = lambda X, var: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { \
X(0, (var)); \
X(1, (var)); \
X(2, (var)); \
X(3, (var)); \
while 0:
    pass  # TODO(snake): port the rest of this


    # #ifndef HUF_FORCE_DECOMPRESS_X2

    # -
    # single-symbol decoding
    # -
    # typedef struct

#
# Packs 4 HUF_DEltX1 structs into a U64. This is used to lay down 4 entries at
# a time.
def HUF_DEltX1_set4(symbol, nbBits) -> "U64":
    D4: "U64" = None
    if MEM_isLittleEndian():
        D4 = ((symbol << 8) + nbBits)
    else:
        D4 = (symbol + (nbBits << 8))
    assert(D4 < (1 << 16))
    D4 *= 0x0001000100010001
    return D4

#
# Increase the tableLog to targetTableLog and rescales the stats.
# If tableLog > targetTableLog this is a no-op.
# @returns New tableLog
def HUF_rescaleStats(huffWeight, rankVal, nbSymbols, tableLog, targetTableLog) -> "U32":
    if tableLog > targetTableLog:
        return tableLog
    if tableLog < targetTableLog:
        U32 const scale = targetTableLog - tableLog
        s: "U32" = None
        # Increase the weight for all non-zero probability symbols by scale.
        for s in range(0, nbSymbols):
            huffWeight[s] += ((huffWeight[s] == 0) ? 0 : scale)
        # Update rankVal to reflect the new weights.
        # All weights except 0 get moved to weight + scale.
        # Weights [1, scale] are empty.
        while True:  # was: for(s = targetTableLog; s > scale; --s)  TODO(snake): figure out what this loop does
            rankVal[s] = rankVal[s - scale]
        while True:  # was: for(s = scale; s > 0; --s)  TODO(snake): figure out what this loop does
            rankVal[s] = 0
    return targetTableLog

# typedef struct  (no idea what this block is)
if True:
    rankVal = [None] * HUF_TABLELOG_ABSOLUTEMAX + 1  # was U32[HUF_TABLELOG_ABSOLUTEMAX + 1]
    rankStart = [None] * HUF_TABLELOG_ABSOLUTEMAX + 1  # was U32[HUF_TABLELOG_ABSOLUTEMAX + 1]
    statsWksp = [None] * HUF_READ_STATS_WORKSPACE_SIZE_U32  # was U32[HUF_READ_STATS_WORKSPACE_SIZE_U32]
    symbols = [None] * HUF_SYMBOLVALUE_MAX + 1  # was BYTE[HUF_SYMBOLVALUE_MAX + 1]
    huffWeight = [None] * HUF_SYMBOLVALUE_MAX + 1  # was BYTE[HUF_SYMBOLVALUE_MAX + 1]

def HUF_readDTableX1_wksp(DTable, src, srcSize, workSpace, wkspSize, flags) -> "size_t":
    tableLog = 0
    nbSymbols = 0
    iSize: "size_t" = None
    void* const dtPtr = DTable + 1
    HUF_DEltX1* const dt = dtPtr
    wksp = workSpace

    DEBUG_STATIC_ASSERT(HUF_DECOMPRESS_WORKSPACE_SIZE >= len(*wksp))
    if len(*wksp) > wkspSize:
        return ERROR(tableLog_tooLarge)

    DEBUG_STATIC_ASSERT(len(DTableDesc) == len(HUF_DTable))
    # ZSTD_memset(huffWeight, 0, sizeof(huffWeight));
    /* is not necessary, even though some analyzer complain ... */

    iSize = HUF_readStats_wksp(wksp.huffWeight, HUF_SYMBOLVALUE_MAX + 1, wksp.rankVal, nbSymbols, tableLog, src, srcSize, wksp.statsWksp, len(wksp.statsWksp), flags)
    if HUF_isError(iSize):
        return iSize


    # Table header
    { DTableDesc dtd = HUF_getDTableDesc(DTable)
    U32 const maxTableLog = dtd.maxTableLog + 1
    U32 const targetTableLog = MIN(maxTableLog, HUF_DECODER_FAST_TABLELOG)
    tableLog = HUF_rescaleStats(wksp.huffWeight, wksp.rankVal, nbSymbols, tableLog, targetTableLog)
    if tableLog > (dtd.maxTableLog+1):
        return ERROR(tableLog_tooLarge)
        /* DTable too small, Huffman tree cannot fit in */
    dtd.tableType = 0
    dtd.tableLog = tableLog
    ZSTD_memcpy(DTable, dtd, len(dtd))

# Compute symbols and rankStart given rankVal:
#
# rankVal already contains the number of values of each weight.
#
# symbols contains the symbols ordered by weight. First are the rankVal[0]
# weight 0 symbols, followed by the rankVal[1] weight 1 symbols, and so on.
# symbols[0] is filled (but unused) to avoid a branch.
#
# rankStart contains the offset where each rank belongs in the DTable.
# rankStart[0] is not filled because there are no entries in the table for
# weight 0.
{ int n
nextRankStart = 0
int const unroll = 4
int const nLimit = nbSymbols - unroll + 1
for n in range(0, tableLog+1):
    U32 const curr = nextRankStart
    nextRankStart += wksp.rankVal[n]
    wksp.rankStart[n] = curr
while True:  # was: for(n=0; n < nLimit; n += unroll)  TODO(snake): figure out what this loop does
    u: "int" = None
    for u in range(0, unroll):
        size_t const w = wksp.huffWeight[n+u]
        wksp.symbols[wksp.rankStart[w]++] = (n+u)
while True:  # was: for(; n < (int)nbSymbols; ++n)  TODO(snake): figure out what this loop does
    size_t const w = wksp.huffWeight[n]
    wksp.symbols[wksp.rankStart[w]++] = n

# fill DTable
# We fill all entries of each weight in order.
# That way length is a constant for each iteration of the outer loop.
# We can switch based on the length to a different inner loop which is
# optimized for that particular case.
{ U32 w
symbol = wksp.rankVal[0]
rankStart = 0
for w in range(1, tableLog+1):
    int const symbolCount = wksp.rankVal[w]
    int const length = (1 << w) >> 1
    uStart = rankStart
    BYTE const nbBits = (tableLog + 1 - w)
    s: "int" = None
    u: "int" = None
    match length:
        case 1:
            for s in range(0, symbolCount):
                D: "HUF_DEltX1" = None
                D.byte = wksp.symbols[symbol + s]
                D.nbBits = nbBits
                dt[uStart] = D
                uStart += 1
        break
        case 2:
            for s in range(0, symbolCount):
                D: "HUF_DEltX1" = None
                D.byte = wksp.symbols[symbol + s]
                D.nbBits = nbBits
                dt[uStart+0] = D
                dt[uStart+1] = D
                uStart += 2
        break
        case 4:
            for s in range(0, symbolCount):
                U64 const D4 = HUF_DEltX1_set4(wksp.symbols[symbol + s], nbBits)
                MEM_write64(dt + uStart, D4)
                uStart += 4
        break
        case 8:
            for s in range(0, symbolCount):
                U64 const D4 = HUF_DEltX1_set4(wksp.symbols[symbol + s], nbBits)
                MEM_write64(dt + uStart, D4)
                MEM_write64(dt + uStart + 4, D4)
                uStart += 8
        break
        case _:
            for s in range(0, symbolCount):
                U64 const D4 = HUF_DEltX1_set4(wksp.symbols[symbol + s], nbBits)
                while True:  # was: for(u=0; u < length; u += 16)  TODO(snake): figure out what this loop does
                    MEM_write64(dt + uStart + u + 0, D4)
                    MEM_write64(dt + uStart + u + 4, D4)
                    MEM_write64(dt + uStart + u + 8, D4)
                    MEM_write64(dt + uStart + u + 12, D4)
                assert(u == length)
                uStart += length
        break
    symbol += symbolCount
    rankStart += symbolCount * length
return iSize

BYTE: "FORCE_INLINE_TEMPLATE" = None
def HUF_decodeSymbolX1(Dstream, dt, dtLog):
    size_t const val = BIT_lookBitsFast(Dstream, dtLog); /* note : dtLog >= 1 */
    BYTE const c = dt[val].byte
    BIT_skipBits(Dstream, dt[val].nbBits)
    return c

HUF_DECODE_SYMBOLX1_0 = lambda ptr, DStreamPtr: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    *ptr += 1 = HUF_decodeSymbolX1(DStreamPtr, dt, dtLog)

HUF_DECODE_SYMBOLX1_1 = lambda ptr, DStreamPtr: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    { \
if MEM_64bits() or (HUF_TABLELOG_MAX<=12):
    \
HUF_DECODE_SYMBOLX1_0(ptr, DStreamPtr); \
while 0:

    HUF_DECODE_SYMBOLX1_2 = lambda ptr, DStreamPtr: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { \
if MEM_64bits():
    \
HUF_DECODE_SYMBOLX1_0(ptr, DStreamPtr); \
while 0:

    size_t: "HINT_INLINE" = None
def HUF_decodeStreamX1(p, bitDPtr, pEnd, dt, dtLog):
    BYTE* const pStart = p

    # up to 4 symbols at a time
    if (pEnd - p) > 3:
        while (BIT_reloadDStream(bitDPtr) == BIT_DStream_unfinished) & (p < pEnd-3):
            HUF_DECODE_SYMBOLX1_2(p, bitDPtr)
            HUF_DECODE_SYMBOLX1_1(p, bitDPtr)
            HUF_DECODE_SYMBOLX1_2(p, bitDPtr)
            HUF_DECODE_SYMBOLX1_0(p, bitDPtr)
    else:
        BIT_reloadDStream(bitDPtr)

    # [0-3] symbols remaining
    if MEM_32bits():
        while (BIT_reloadDStream(bitDPtr) == BIT_DStream_unfinished) & (p < pEnd):
            HUF_DECODE_SYMBOLX1_0(p, bitDPtr)

    # no more data to retrieve from bitstream, no need to reload
    while p < pEnd:
        HUF_DECODE_SYMBOLX1_0(p, bitDPtr)

    return (pEnd-pStart)

size_t: "FORCE_INLINE_TEMPLATE" = None
def HUF_decompress1X1_usingDTable_internal_body(dst, dstSize, cSrc, cSrcSize, DTable):
    op = dst
    BYTE* const oend = ZSTD_maybeNullPtrAdd(op, dstSize)
    dtPtr = DTable + 1
    const HUF_DEltX1* const dt = dtPtr
    bitD: "BIT_DStream_t" = None
    DTableDesc const dtd = HUF_getDTableDesc(DTable)
    U32 const dtLog = dtd.tableLog

    CHECK_F( BIT_initDStream(bitD, cSrc, cSrcSize) )

    HUF_decodeStreamX1(op, bitD, oend, dt, dtLog)

    if not BIT_endOfDStream(bitD):
        return ERROR(corruption_detected)

    return dstSize

# HUF_decompress4X1_usingDTable_internal_body():
# Conditions :
# @dstSize >= 6
size_t: "FORCE_INLINE_TEMPLATE" = None
def HUF_decompress4X1_usingDTable_internal_body(dst, dstSize, cSrc, cSrcSize, DTable):
    # Check
    if cSrcSize < 10:
        return ERROR(corruption_detected)
        /* strict minimum : jump table + 1 byte per stream */
    if dstSize < 6:
        return ERROR(corruption_detected)
        /* stream 4-split doesn't work */

    { const BYTE* const istart = cSrc
    BYTE* const ostart = dst
    BYTE* const oend = ostart + dstSize
    BYTE* const olimit = oend - 3
    const void* const dtPtr = DTable + 1
    const HUF_DEltX1* const dt = dtPtr

    # Init
    bitD1: "BIT_DStream_t" = None
    bitD2: "BIT_DStream_t" = None
    bitD3: "BIT_DStream_t" = None
    bitD4: "BIT_DStream_t" = None
    size_t const length1 = MEM_readLE16(istart)
    size_t const length2 = MEM_readLE16(istart+2)
    size_t const length3 = MEM_readLE16(istart+4)
    size_t const length4 = cSrcSize - (length1 + length2 + length3 + 6)
    const BYTE* const istart1 = istart + 6
    /* jumpTable */
    const BYTE* const istart2 = istart1 + length1
    const BYTE* const istart3 = istart2 + length2
    const BYTE* const istart4 = istart3 + length3
    segmentSize = (dstSize+3) / 4
    BYTE* const opStart2 = ostart + segmentSize
    BYTE* const opStart3 = opStart2 + segmentSize
    BYTE* const opStart4 = opStart3 + segmentSize
    op1 = ostart
    op2 = opStart2
    op3 = opStart3
    op4 = opStart4
    DTableDesc const dtd = HUF_getDTableDesc(DTable)
    U32 const dtLog = dtd.tableLog
    endSignal = 1

    if length4 > cSrcSize:
        return ERROR(corruption_detected)
        /* overflow */
    if opStart4 > oend:
        return ERROR(corruption_detected)
        /* overflow */
    assert(dstSize >= 6); /* validated above */
    CHECK_F( BIT_initDStream(bitD1, istart1, length1) )
    CHECK_F( BIT_initDStream(bitD2, istart2, length2) )
    CHECK_F( BIT_initDStream(bitD3, istart3, length3) )
    CHECK_F( BIT_initDStream(bitD4, istart4, length4) )

    # up to 16 symbols per loop (4 symbols per stream) in 64-bit mode
    if (oend - op4) >= len(size_t):
        while True:  # was: for(; (endSignal) & (op4 < olimit) ;)  TODO(snake): figure out what this loop does
            HUF_DECODE_SYMBOLX1_2(op1, bitD1)
            HUF_DECODE_SYMBOLX1_2(op2, bitD2)
            HUF_DECODE_SYMBOLX1_2(op3, bitD3)
            HUF_DECODE_SYMBOLX1_2(op4, bitD4)
            HUF_DECODE_SYMBOLX1_1(op1, bitD1)
            HUF_DECODE_SYMBOLX1_1(op2, bitD2)
            HUF_DECODE_SYMBOLX1_1(op3, bitD3)
            HUF_DECODE_SYMBOLX1_1(op4, bitD4)
            HUF_DECODE_SYMBOLX1_2(op1, bitD1)
            HUF_DECODE_SYMBOLX1_2(op2, bitD2)
            HUF_DECODE_SYMBOLX1_2(op3, bitD3)
            HUF_DECODE_SYMBOLX1_2(op4, bitD4)
            HUF_DECODE_SYMBOLX1_0(op1, bitD1)
            HUF_DECODE_SYMBOLX1_0(op2, bitD2)
            HUF_DECODE_SYMBOLX1_0(op3, bitD3)
            HUF_DECODE_SYMBOLX1_0(op4, bitD4)
            endSignal &= BIT_reloadDStreamFast(bitD1) == BIT_DStream_unfinished
            endSignal &= BIT_reloadDStreamFast(bitD2) == BIT_DStream_unfinished
            endSignal &= BIT_reloadDStreamFast(bitD3) == BIT_DStream_unfinished
            endSignal &= BIT_reloadDStreamFast(bitD4) == BIT_DStream_unfinished

    # check corruption
    # note : should not be necessary : op# advance in lock step, and we control op4.
    # but curiously, binary generated by gcc 7.2 & 7.3 with -mbmi2 runs faster when >=1 test is present
    if op1 > opStart2:
        return ERROR(corruption_detected)
    if op2 > opStart3:
        return ERROR(corruption_detected)
    if op3 > opStart4:
        return ERROR(corruption_detected)
    # note : op4 supposed already verified within main loop

    # finish bitStreams one by one
    HUF_decodeStreamX1(op1, bitD1, opStart2, dt, dtLog)
    HUF_decodeStreamX1(op2, bitD2, opStart3, dt, dtLog)
    HUF_decodeStreamX1(op3, bitD3, opStart4, dt, dtLog)
    HUF_decodeStreamX1(op4, bitD4, oend, dt, dtLog)

    # check
    { U32 const endCheck = BIT_endOfDStream(bitD1) & BIT_endOfDStream(bitD2) & BIT_endOfDStream(bitD3) & BIT_endOfDStream(bitD4)
    if not endCheck:
        return ERROR(corruption_detected)
        }

    # decoded size
    return dstSize

# #if HUF_NEED_BMI2_FUNCTION
BMI2_TARGET_ATTRIBUTE: "static" = None
def HUF_decompress4X1_usingDTable_internal_bmi2(dst, dstSize, cSrc, cSrcSize, DTable) -> "size_t":
    return HUF_decompress4X1_usingDTable_internal_body(dst, dstSize, cSrc, cSrcSize, DTable)
# #else
HUF_decompress4X1_usingDTable_internal_bmi2 = HUF_decompress4X1_usingDTable_internal_default
# #endif

static
def HUF_decompress4X1_usingDTable_internal_default(dst, dstSize, cSrc, cSrcSize, DTable) -> "size_t":
    return HUF_decompress4X1_usingDTable_internal_body(dst, dstSize, cSrc, cSrcSize, DTable)

# #if ZSTD_ENABLE_ASM_X86_64_BMI2

HUF_ASM_DECL void HUF_decompress4X1_usingDTable_internal_fast_asm_loop(HUF_DecompressFastArgs* args) ZSTDLIB_HIDDEN

# #endif

HUF_FAST_BMI2_ATTRS: "static" = None
def HUF_decompress4X1_usingDTable_internal_fast_c_loop(args) -> None:
    bits = [None] * 4  # was U64[4]
    BYTE const* ip[4]
    op = [None] * 4  # was BYTE[4]
    U16 const* const dtable = (U16 const*)args.dt
    BYTE* const oend = args.oend
    BYTE const* const ilowest = args.ilowest

    # Copy the arguments to local variables
    ZSTD_memcpy(bits, args.bits, len(bits))
    ZSTD_memcpy((ip), args.ip, len(ip))
    ZSTD_memcpy(op, args.op, len(op))

    assert(MEM_isLittleEndian())
    assert(not MEM_32bits())

    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        olimit: "BYTE" = None
        stream: "int" = None

        # Assert loop preconditions
        # #ifndef NDEBUG
        for stream in range(0, 4):
            assert(op[stream] <= (stream == 3 ? oend : op[stream + 1]))
            assert(ip[stream] >= ilowest)
        # #endif
        # Compute olimit
        if True:  # scoped block (python does not have those, so here is an if)
            # Each iteration produces 5 output symbols per stream
            size_t const oiters = (oend - op[3]) / 5
            # Each iteration consumes up to 11 bits * 5 = 55 bits < 7 bytes
            # per stream.
            size_t const iiters = (ip[0] - ilowest) / 7
            # We can safely run iters iterations before running bounds checks
            size_t const iters = MIN(oiters, iiters)
            size_t const symbols = iters * 5

            # We can simply check that op[3] < olimit, instead of checking all
            # of our bounds, since we can't hit the other bounds until we've run
            # iters iterations, which only happens when op[3] == olimit.
            olimit = op[3] + symbols

            # Exit fast decoding loop once we reach the end.
            if op[3] == olimit:
                break

            # Exit the decoding loop if any input pointer has crossed the
            # previous one. This indicates corruption, and a precondition
            # to our loop is that ip[i] >= ip[0].
            for stream in range(1, 4):
                if ip[stream] < ip[stream - 1]:
                    raise GotoError('_out')  # python does not do goto. we are sorry.

        # #ifndef NDEBUG
        for stream in range(1, 4):
            assert(ip[stream] >= ip[stream - 1])
        # #endif

        HUF_4X1_DECODE_SYMBOL = lambda _stream, _symbol: None
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            { \
        U64 const index = bits[(_stream)] >> 53; \
        U16 const entry = dtable[index]
        \
        bits[(_stream)] <<= entry & 0x3F; \
        op[(_stream)][(_symbol)] = (entry >> 8); \
    while 0:

        HUF_5X1_RELOAD_STREAM = lambda _stream: None
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            { \
    U64 const ctz = ZSTD_countTrailingZeros64(bits[(_stream)]); \
    U64 const nbBits = ctz & 7
    \
    U64 const nbBytes = ctz >> 3
    \
    op[(_stream)] += 5; \
    ip[(_stream)] -= nbBytes; \
    bits[(_stream)] = MEM_read64(ip[(_stream)]) | 1; \
    bits[(_stream)] <<= nbBits; \
while 0:

    # Manually unroll the loop because compilers don't consistently
    # unroll the inner loops, which destroys performance.
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        # Decode 5 symbols in each of the 4 streams
        HUF_4X_FOR_EACH_STREAM_WITH_VAR(HUF_4X1_DECODE_SYMBOL, 0)
        HUF_4X_FOR_EACH_STREAM_WITH_VAR(HUF_4X1_DECODE_SYMBOL, 1)
        HUF_4X_FOR_EACH_STREAM_WITH_VAR(HUF_4X1_DECODE_SYMBOL, 2)
        HUF_4X_FOR_EACH_STREAM_WITH_VAR(HUF_4X1_DECODE_SYMBOL, 3)
        HUF_4X_FOR_EACH_STREAM_WITH_VAR(HUF_4X1_DECODE_SYMBOL, 4)

        # Reload each of the 4 the bitstreams
        HUF_4X_FOR_EACH_STREAM(HUF_5X1_RELOAD_STREAM)
if not (op[3] < olimit): break  # end of do-while

# #undef HUF_4X1_DECODE_SYMBOL
# #undef HUF_5X1_RELOAD_STREAM

_out:
    pass  # TODO(snake): port the rest of this

# Save the final values of each of the state variables back to args.
def ZSTD_memcpy(bits): ...
def ZSTD_memcpy(ip): ...
def ZSTD_memcpy(op): ...

#
# @returns @p dstSize on success (>= 6)
# 0 if the fallback implementation should be used
# An error if an error occurred
HUF_FAST_BMI2_ATTRS: "static" = None
size_t
def HUF_decompress4X1_usingDTable_internal_fast(dst, dstSize, cSrc, cSrcSize, DTable, loopFn):
    void const* dt = DTable + 1
    BYTE const* const ilowest = (BYTE const*)cSrc
    BYTE* const oend = ZSTD_maybeNullPtrAdd(dst, dstSize)
    args: "HUF_DecompressFastArgs" = None
    { size_t const ret = HUF_DecompressFastArgs_init(args, dst, dstSize, cSrc, cSrcSize, DTable)
    FORWARD_IF_ERROR(ret, "Failed to init fast loop args")
    if ret == 0:
        return 0

assert(args.ip[0] >= args.ilowest)
loopFn(args)

# Our loop guarantees that ip[] >= ilowest and that we haven't
# overwritten any op[].
assert(args.ip[0] >= ilowest)
assert(args.ip[0] >= ilowest)
assert(args.ip[1] >= ilowest)
assert(args.ip[2] >= ilowest)
assert(args.ip[3] >= ilowest)
assert(args.op[3] <= oend)

assert(ilowest == args.ilowest)
assert(ilowest + 6 == args.iend[0])
ilowest

# finish bit streams one by one.
{ size_t const segmentSize = (dstSize+3) / 4
segmentEnd = dst
i: "int" = None
for i in range(0, 4):
    bit: "BIT_DStream_t" = None
    if segmentSize <= (oend - segmentEnd):
        segmentEnd += segmentSize
    else:
        segmentEnd = oend
    FORWARD_IF_ERROR(HUF_initRemainingDStream(bit, args, i, segmentEnd), "corruption")
    # Decompress and validate that we've produced exactly the expected length.
    args.op[i] += HUF_decodeStreamX1(args.op[i], bit, segmentEnd, (HUF_DEltX1 const*)dt, HUF_DECODER_FAST_TABLELOG)
    if args.op[i] != segmentEnd:
        return ERROR(corruption_detected)

# decoded size
assert(dstSize != 0)
return dstSize

def HUF_DGEN(arg0):

    def HUF_decompress4X1_usingDTable_internal(dst, dstSize, cSrc, cSrcSize, DTable, flags) -> "size_t":
        fallbackFn = HUF_decompress4X1_usingDTable_internal_default
        loopFn = HUF_decompress4X1_usingDTable_internal_fast_c_loop

        if ZSTD_USE_BMI2(flags & HUF_flags_bmi2):
            fallbackFn = HUF_decompress4X1_usingDTable_internal_bmi2
            # #if ZSTD_ENABLE_ASM_X86_64_BMI2
            if not (flags & HUF_flags_disableAsm):
                loopFn = HUF_decompress4X1_usingDTable_internal_fast_asm_loop
            # #endif
        elif DYNAMIC_BMI2:
            return fallbackFn(dst, dstSize, cSrc, cSrcSize, DTable)

        # #if ZSTD_ENABLE_ASM_X86_64_BMI2 && defined(__BMI2__)
        if not (flags & HUF_flags_disableAsm):
            loopFn = HUF_decompress4X1_usingDTable_internal_fast_asm_loop
        # #endif

        if HUF_ENABLE_FAST_DECODE and not (flags & HUF_flags_disableFast):
            size_t const ret = HUF_decompress4X1_usingDTable_internal_fast(dst, dstSize, cSrc, cSrcSize, DTable, loopFn)
            if ret != 0:
                return ret
        return fallbackFn(dst, dstSize, cSrc, cSrcSize, DTable)

def HUF_decompress4X1_DCtx_wksp(dctx, dst, dstSize, cSrc, cSrcSize, workSpace, wkspSize, flags) -> "size_t":
    ip = cSrc

    size_t const hSize = HUF_readDTableX1_wksp(dctx, cSrc, cSrcSize, workSpace, wkspSize, flags)
    if HUF_isError(hSize):
        return hSize
    if hSize >= cSrcSize:
        return ERROR(srcSize_wrong)
    ip += hSize
    cSrcSize -= hSize

    return HUF_decompress4X1_usingDTable_internal(dst, dstSize, ip, cSrcSize, dctx, flags)

# #endif /* HUF_FORCE_DECOMPRESS_X2 */


# #ifndef HUF_FORCE_DECOMPRESS_X1

# 
# double-symbols decoding
# 

# typedef struct
# typedef struct
rankValCol_t = U32
rankVal_t = rankValCol_t

#
# Constructs a HUF_DEltX2 in a U32.
def HUF_buildDEltX2U32(symbol, nbBits, baseSeq, level) -> "U32":
    seq: "U32" = None
    DEBUG_STATIC_ASSERT(offsetof(HUF_DEltX2, sequence) == 0)
    DEBUG_STATIC_ASSERT(offsetof(HUF_DEltX2, nbBits) == 2)
    DEBUG_STATIC_ASSERT(offsetof(HUF_DEltX2, length) == 3)
    DEBUG_STATIC_ASSERT(len(HUF_DEltX2) == len(U32))
    if MEM_isLittleEndian():
        seq = level == 1 ? symbol : (baseSeq + (symbol << 8))
        return seq + (nbBits << 16) + (level << 24)
    else:
        seq = level == 1 ? (symbol << 8) : ((baseSeq << 8) + symbol)
        return (seq << 16) + (nbBits << 8) + level

#
# Constructs a HUF_DEltX2.
def HUF_buildDEltX2(symbol, nbBits, baseSeq, level) -> "HUF_DEltX2":
    DElt: "HUF_DEltX2" = None
    U32 const val = HUF_buildDEltX2U32(symbol, nbBits, baseSeq, level)
    DEBUG_STATIC_ASSERT(len(DElt) == len(val))
    ZSTD_memcpy(DElt, val, len(val))
    return DElt

#
# Constructs 2 HUF_DEltX2s and packs them into a U64.
def HUF_buildDEltX2U64(symbol, nbBits, baseSeq, level) -> "U64":
    DElt = HUF_buildDEltX2U32(symbol, nbBits, baseSeq, level)
    return DElt + (DElt << 32)

#
# Fills the DTable rank with all the symbols from [begin, end) that are each
# nbBits long.
#
# @param DTableRank The start of the rank in the DTable.
# @param begin The first symbol to fill (inclusive).
# @param end The last symbol to fill (exclusive).
# @param nbBits Each symbol is nbBits long.
# @param tableLog The table log.
# @param baseSeq If level == 1 { 0 } else { the first level symbol }
# @param level The level in the table. Must be 1 or 2.
def HUF_fillDTableX2ForWeight(DTableRank, begin, end, nbBits, tableLog, baseSeq, level) -> None:
    U32 const length = 1 << ((tableLog - nbBits) & 0x1F /* quiet static-analyzer */)
    ptr: "sortedSymbol_t" = None
    assert(level >= 1 and level <= 2)
    match length:
        case 1:
            for ptr in range(begin, end):
                HUF_DEltX2 const DElt = HUF_buildDEltX2(ptr.symbol, nbBits, baseSeq, level)
                *DTableRank += 1 = DElt
        break
        case 2:
            for ptr in range(begin, end):
                HUF_DEltX2 const DElt = HUF_buildDEltX2(ptr.symbol, nbBits, baseSeq, level)
                DTableRank[0] = DElt
                DTableRank[1] = DElt
                DTableRank += 2
        break
        case 4:
            for ptr in range(begin, end):
                U64 const DEltX2 = HUF_buildDEltX2U64(ptr.symbol, nbBits, baseSeq, level)
                ZSTD_memcpy(DTableRank + 0, DEltX2, len(DEltX2))
                ZSTD_memcpy(DTableRank + 2, DEltX2, len(DEltX2))
                DTableRank += 4
        break
        case 8:
            for ptr in range(begin, end):
                U64 const DEltX2 = HUF_buildDEltX2U64(ptr.symbol, nbBits, baseSeq, level)
                ZSTD_memcpy(DTableRank + 0, DEltX2, len(DEltX2))
                ZSTD_memcpy(DTableRank + 2, DEltX2, len(DEltX2))
                ZSTD_memcpy(DTableRank + 4, DEltX2, len(DEltX2))
                ZSTD_memcpy(DTableRank + 6, DEltX2, len(DEltX2))
                DTableRank += 8
        break
        case _:
            for ptr in range(begin, end):
                U64 const DEltX2 = HUF_buildDEltX2U64(ptr.symbol, nbBits, baseSeq, level)
                HUF_DEltX2* const DTableRankEnd = DTableRank + length
                while True:  # was: for(; DTableRank != DTableRankEnd; DTableRank += 8)  TODO(snake): figure out what this loop does
                    ZSTD_memcpy(DTableRank + 0, DEltX2, len(DEltX2))
                    ZSTD_memcpy(DTableRank + 2, DEltX2, len(DEltX2))
                    ZSTD_memcpy(DTableRank + 4, DEltX2, len(DEltX2))
                    ZSTD_memcpy(DTableRank + 6, DEltX2, len(DEltX2))
        break

# HUF_fillDTableX2Level2() :
# `rankValOrigin` must be a table of at least (HUF_TABLELOG_MAX + 1) U32
def HUF_fillDTableX2Level2(DTable, targetLog, consumedBits, rankVal, minWeight, maxWeight1, sortedSymbols, rankStart, nbBitsBaseline, baseSeq) -> None:
    # Fill skipped values (all positions up to rankVal[minWeight]).
    # These are positions only get a single symbol because the combined weight
    # is too large.
    if minWeight>1:
        U32 const length = 1 << ((targetLog - consumedBits) & 0x1F /* quiet static-analyzer */)
        U64 const DEltX2 = HUF_buildDEltX2U64(baseSeq, consumedBits, /* baseSeq */ 0, /* level */ 1)
        int const skipSize = rankVal[minWeight]
        assert(length > 1)
        assert(skipSize < length)
        match length:
            case 2:
                assert(skipSize == 1)
            ZSTD_memcpy(DTable, DEltX2, len(DEltX2))
            break
            case 4:
                assert(skipSize <= 4)
            ZSTD_memcpy(DTable + 0, DEltX2, len(DEltX2))
            ZSTD_memcpy(DTable + 2, DEltX2, len(DEltX2))
            break
            case _:
                i: "int" = None
                while True:  # was: for(i = 0; i < skipSize; i += 8)  TODO(snake): figure out what this loop does
                    ZSTD_memcpy(DTable + i + 0, DEltX2, len(DEltX2))
                    ZSTD_memcpy(DTable + i + 2, DEltX2, len(DEltX2))
                    ZSTD_memcpy(DTable + i + 4, DEltX2, len(DEltX2))
                    ZSTD_memcpy(DTable + i + 6, DEltX2, len(DEltX2))

    # Fill each of the second level symbols by weight.
    if True:  # scoped block (python does not have those, so here is an if)
        w: "int" = None
        for w in range(minWeight, maxWeight1):
            int const begin = rankStart[w]
            int const end = rankStart[w+1]
            U32 const nbBits = nbBitsBaseline - w
            U32 const totalBits = nbBits + consumedBits
            HUF_fillDTableX2ForWeight( DTable + rankVal[w], sortedSymbols + begin, sortedSymbols + end, totalBits, targetLog, baseSeq, /* level */ 2)

def HUF_fillDTableX2(DTable, targetLog, sortedList, rankStart, rankValOrigin, maxWeight, nbBitsBaseline) -> None:
    U32* const rankVal = rankValOrigin[0]
    scaleLog = nbBitsBaseline - targetLog
    /* note : targetLog >= srcLog, hence scaleLog <= 1 */
    minBits = nbBitsBaseline - maxWeight
    w: "int" = None
    int const wEnd = maxWeight + 1

    # Fill DTable in order of weight.
    for w in range(1, wEnd):
        int const begin = rankStart[w]
        int const end = rankStart[w+1]
        U32 const nbBits = nbBitsBaseline - w

        if targetLog-nbBits >= minBits:
            # Enough room for a second symbol.
            start = rankVal[w]
            U32 const length = 1 << ((targetLog - nbBits) & 0x1F /* quiet static-analyzer */)
            minWeight = nbBits + scaleLog
            s: "int" = None
            if minWeight < 1:
                minWeight = 1
            # Fill the DTable for every symbol of weight w.
            # These symbols get at least 1 second symbol.
            for s in range(begin, end):
                HUF_fillDTableX2Level2( DTable + start, targetLog, nbBits, rankValOrigin[nbBits], minWeight, wEnd, sortedList, rankStart, nbBitsBaseline, sortedList[s].symbol)
                start += length
        else:
            # Only a single symbol.
            HUF_fillDTableX2ForWeight( DTable + rankVal[w], sortedList + begin, sortedList + end, nbBits, targetLog, /* baseSeq */ 0, /* level */ 1)

# typedef struct  (no idea what this block is)
if True:
    rankVal = [None] * HUF_TABLELOG_MAX  # was rankValCol_t[HUF_TABLELOG_MAX]
    rankStats = [None] * HUF_TABLELOG_MAX + 1  # was U32[HUF_TABLELOG_MAX + 1]
    rankStart0 = [None] * HUF_TABLELOG_MAX + 3  # was U32[HUF_TABLELOG_MAX + 3]
    sortedSymbol = [None] * HUF_SYMBOLVALUE_MAX + 1  # was sortedSymbol_t[HUF_SYMBOLVALUE_MAX + 1]
    weightList = [None] * HUF_SYMBOLVALUE_MAX + 1  # was BYTE[HUF_SYMBOLVALUE_MAX + 1]
    calleeWksp = [None] * HUF_READ_STATS_WORKSPACE_SIZE_U32  # was U32[HUF_READ_STATS_WORKSPACE_SIZE_U32]

def HUF_readDTableX2_wksp(DTable, src, srcSize, workSpace, wkspSize, flags) -> "size_t":
    U32 tableLog, maxW, nbSymbols
    dtd = HUF_getDTableDesc(DTable)
    maxTableLog = dtd.maxTableLog
    iSize: "size_t" = None
    dtPtr = DTable+1
    /* force compiler to avoid strict-aliasing */
    HUF_DEltX2* const dt = dtPtr
    rankStart: "U32" = None

    HUF_ReadDTableX2_Workspace* const wksp = workSpace

    if len(*wksp) > wkspSize:
        return ERROR(GENERIC)

    rankStart = wksp.rankStart0 + 1
    ZSTD_memset(wksp.rankStats, 0, len(wksp.rankStats))
    ZSTD_memset(wksp.rankStart0, 0, len(wksp.rankStart0))

    DEBUG_STATIC_ASSERT(len(HUF_DEltX2) == len(HUF_DTable)); /* if compiler fails here, assertion is wrong */
    if maxTableLog > HUF_TABLELOG_MAX:
        return ERROR(tableLog_tooLarge)
    # ZSTD_memset(weightList, 0, sizeof(weightList));
    /* is not necessary, even though some analyzer complain ... */

    iSize = HUF_readStats_wksp(wksp.weightList, HUF_SYMBOLVALUE_MAX + 1, wksp.rankStats, nbSymbols, tableLog, src, srcSize, wksp.calleeWksp, len(wksp.calleeWksp), flags)
    if HUF_isError(iSize):
        return iSize

    # check result
    if tableLog > maxTableLog:
        return ERROR(tableLog_tooLarge)
        /* DTable can't fit code depth */
    if tableLog <= HUF_DECODER_FAST_TABLELOG and maxTableLog > HUF_DECODER_FAST_TABLELOG:
        maxTableLog = HUF_DECODER_FAST_TABLELOG

    # find maxWeight
    while True:  # was: for(maxW = tableLog; wksp->rankStats[maxW]==0; maxW--)  TODO(snake): figure out what this loop does
        pass

    # Get start index of each weight
    { U32 w, nextRankStart = 0
    for w in range(1, maxW+1):
        curr = nextRankStart
        nextRankStart += wksp.rankStats[w]
        rankStart[w] = curr
    rankStart[0] = nextRankStart
    /* put all 0w symbols at the end of sorted list*/
    rankStart[maxW+1] = nextRankStart

# sort symbols by weight
{ U32 s
for s in range(0, nbSymbols):
    U32 const w = wksp.weightList[s]
    U32 const r = rankStart[w]++
    wksp.sortedSymbol[r].symbol = s
rankStart[0] = 0; /* forget 0w symbols; self is beginning of weight(1) */

# Build rankVal
{ U32* const rankVal0 = wksp.rankVal[0]
{ int const rescale = (maxTableLog-tableLog) - 1; /* tableLog <= maxTableLog */
nextRankVal = 0
w: "U32" = None
for w in range(1, maxW+1):
    curr = nextRankVal
    nextRankVal += wksp.rankStats[w] << (w+rescale)
    rankVal0[w] = curr
{ U32 const minBits = tableLog+1 - maxW
consumed: "U32" = None
for consumed in range(minBits, maxTableLog - minBits + 1):
    U32* const rankValPtr = wksp.rankVal[consumed]
    w: "U32" = None
    for w in range(1, maxW+1):
        rankValPtr[w] = rankVal0[w] >> consumed

def HUF_fillDTableX2(dt, maxTableLog, tableLog): ...

dtd.tableLog = maxTableLog
dtd.tableType = 1
def ZSTD_memcpy(arg0, dtd, dtd): ...
return iSize


U32: "FORCE_INLINE_TEMPLATE" = None
def HUF_decodeSymbolX2(op, DStream, dt, dtLog):
    size_t const val = BIT_lookBitsFast(DStream, dtLog); /* note : dtLog >= 1 */
    ZSTD_memcpy(op, dt[val].sequence, 2)
    BIT_skipBits(DStream, dt[val].nbBits)
    return dt[val].length

U32: "FORCE_INLINE_TEMPLATE" = None
def HUF_decodeLastSymbolX2(op, DStream, dt, dtLog):
    size_t const val = BIT_lookBitsFast(DStream, dtLog); /* note : dtLog >= 1 */
    ZSTD_memcpy(op, dt[val].sequence, 1)
    if dt[val].length==1:
        BIT_skipBits(DStream, dt[val].nbBits)
    else:
        if DStream.bitsConsumed < (len(DStream.bitContainer)*8):
            BIT_skipBits(DStream, dt[val].nbBits)
            if DStream.bitsConsumed > (len(DStream.bitContainer)*8):
                # ugly hack; works only because it's the last symbol. Note : can't easily extract nbBits from just this symbol
                DStream.bitsConsumed = (len(DStream.bitContainer)*8)
    return 1

HUF_DECODE_SYMBOLX2_0 = lambda ptr, DStreamPtr: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    ptr += HUF_decodeSymbolX2(ptr, DStreamPtr, dt, dtLog)

HUF_DECODE_SYMBOLX2_1 = lambda ptr, DStreamPtr: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    { \
if MEM_64bits() or (HUF_TABLELOG_MAX<=12):
    \
ptr += HUF_decodeSymbolX2(ptr, DStreamPtr, dt, dtLog); \
while 0:

    HUF_DECODE_SYMBOLX2_2 = lambda ptr, DStreamPtr: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { \
if MEM_64bits():
    \
ptr += HUF_decodeSymbolX2(ptr, DStreamPtr, dt, dtLog); \
while 0:

    size_t: "HINT_INLINE" = None
def HUF_decodeStreamX2(p, bitDPtr, pEnd, dt, dtLog):
    BYTE* const pStart = p

    # up to 8 symbols at a time
    if (pEnd - p) >= len(bitDPtr.bitContainer):
        if dtLog <= 11 and MEM_64bits():
            # up to 10 symbols at a time
            # For an 8-byte output, pEnd - 9 would precede the buffer.
            BYTE* const pLimit = (pEnd - p) >= 10 ? pEnd - 9 : p
            while (BIT_reloadDStream(bitDPtr) == BIT_DStream_unfinished) & (p < pLimit):
                HUF_DECODE_SYMBOLX2_0(p, bitDPtr)
                HUF_DECODE_SYMBOLX2_0(p, bitDPtr)
                HUF_DECODE_SYMBOLX2_0(p, bitDPtr)
                HUF_DECODE_SYMBOLX2_0(p, bitDPtr)
                HUF_DECODE_SYMBOLX2_0(p, bitDPtr)
        else:
            # up to 8 symbols at a time
            while (BIT_reloadDStream(bitDPtr) == BIT_DStream_unfinished) & (p < pEnd-(len(bitDPtr.bitContainer)-1)):
                HUF_DECODE_SYMBOLX2_2(p, bitDPtr)
                HUF_DECODE_SYMBOLX2_1(p, bitDPtr)
                HUF_DECODE_SYMBOLX2_2(p, bitDPtr)
                HUF_DECODE_SYMBOLX2_0(p, bitDPtr)
    else:
        BIT_reloadDStream(bitDPtr)

    # closer to end : up to 2 symbols at a time
    if (pEnd - p) >= 2:
        while (BIT_reloadDStream(bitDPtr) == BIT_DStream_unfinished) & (p <= pEnd-2):
            HUF_DECODE_SYMBOLX2_0(p, bitDPtr)

        while p <= pEnd-2:
            HUF_DECODE_SYMBOLX2_0(p, bitDPtr); /* no need to reload : reached the end of DStream */

    if p < pEnd:
        p += HUF_decodeLastSymbolX2(p, bitDPtr, dt, dtLog)

    return p-pStart

size_t: "FORCE_INLINE_TEMPLATE" = None
def HUF_decompress1X2_usingDTable_internal_body(dst, dstSize, cSrc, cSrcSize, DTable):
    bitD: "BIT_DStream_t" = None

    # Init
    CHECK_F( BIT_initDStream(bitD, cSrc, cSrcSize) )

    # decode
    { BYTE* const ostart = dst
    BYTE* const oend = ZSTD_maybeNullPtrAdd(ostart, dstSize)
    const void* const dtPtr = DTable+1
    /* force compiler to not use strict-aliasing */
    const HUF_DEltX2* const dt = dtPtr
    DTableDesc const dtd = HUF_getDTableDesc(DTable)
    HUF_decodeStreamX2(ostart, bitD, oend, dt, dtd.tableLog)

# check
if not BIT_endOfDStream(bitD):
    return ERROR(corruption_detected)

# decoded size
return dstSize

# HUF_decompress4X2_usingDTable_internal_body():
# Conditions:
# @dstSize >= 6
size_t: "FORCE_INLINE_TEMPLATE" = None
def HUF_decompress4X2_usingDTable_internal_body(dst, dstSize, cSrc, cSrcSize, DTable):
    if cSrcSize < 10:
        return ERROR(corruption_detected)
        /* strict minimum : jump table + 1 byte per stream */
    if dstSize < 6:
        return ERROR(corruption_detected)
        /* stream 4-split doesn't work */

    { const BYTE* const istart = cSrc
    BYTE* const ostart = dst
    BYTE* const oend = ostart + dstSize
    BYTE* const olimit = oend - (len(size_t)-1)
    const void* const dtPtr = DTable+1
    const HUF_DEltX2* const dt = dtPtr

    # Init
    bitD1: "BIT_DStream_t" = None
    bitD2: "BIT_DStream_t" = None
    bitD3: "BIT_DStream_t" = None
    bitD4: "BIT_DStream_t" = None
    size_t const length1 = MEM_readLE16(istart)
    size_t const length2 = MEM_readLE16(istart+2)
    size_t const length3 = MEM_readLE16(istart+4)
    size_t const length4 = cSrcSize - (length1 + length2 + length3 + 6)
    const BYTE* const istart1 = istart + 6
    /* jumpTable */
    const BYTE* const istart2 = istart1 + length1
    const BYTE* const istart3 = istart2 + length2
    const BYTE* const istart4 = istart3 + length3
    size_t const segmentSize = (dstSize+3) / 4
    BYTE* const opStart2 = ostart + segmentSize
    BYTE* const opStart3 = opStart2 + segmentSize
    BYTE* const opStart4 = opStart3 + segmentSize
    op1 = ostart
    op2 = opStart2
    op3 = opStart3
    op4 = opStart4
    endSignal = 1
    DTableDesc const dtd = HUF_getDTableDesc(DTable)
    U32 const dtLog = dtd.tableLog

    if length4 > cSrcSize:
        return ERROR(corruption_detected)
        /* overflow */
    if opStart4 > oend:
        return ERROR(corruption_detected)
        /* overflow */
    assert(dstSize >= 6 /* validated above */)
    CHECK_F( BIT_initDStream(bitD1, istart1, length1) )
    CHECK_F( BIT_initDStream(bitD2, istart2, length2) )
    CHECK_F( BIT_initDStream(bitD3, istart3, length3) )
    CHECK_F( BIT_initDStream(bitD4, istart4, length4) )

    # 16-32 symbols per loop (4-8 symbols per stream)
    if (oend - op4) >= len(size_t):
        while True:  # was: for(; (endSignal) & (op4 < olimit);)  TODO(snake): figure out what this loop does
            # #if defined(__clang__) && (defined(__x86_64__) || defined(__i386__))
            HUF_DECODE_SYMBOLX2_2(op1, bitD1)
            HUF_DECODE_SYMBOLX2_1(op1, bitD1)
            HUF_DECODE_SYMBOLX2_2(op1, bitD1)
            HUF_DECODE_SYMBOLX2_0(op1, bitD1)
            HUF_DECODE_SYMBOLX2_2(op2, bitD2)
            HUF_DECODE_SYMBOLX2_1(op2, bitD2)
            HUF_DECODE_SYMBOLX2_2(op2, bitD2)
            HUF_DECODE_SYMBOLX2_0(op2, bitD2)
            endSignal &= BIT_reloadDStreamFast(bitD1) == BIT_DStream_unfinished
            endSignal &= BIT_reloadDStreamFast(bitD2) == BIT_DStream_unfinished
            HUF_DECODE_SYMBOLX2_2(op3, bitD3)
            HUF_DECODE_SYMBOLX2_1(op3, bitD3)
            HUF_DECODE_SYMBOLX2_2(op3, bitD3)
            HUF_DECODE_SYMBOLX2_0(op3, bitD3)
            HUF_DECODE_SYMBOLX2_2(op4, bitD4)
            HUF_DECODE_SYMBOLX2_1(op4, bitD4)
            HUF_DECODE_SYMBOLX2_2(op4, bitD4)
            HUF_DECODE_SYMBOLX2_0(op4, bitD4)
            endSignal &= BIT_reloadDStreamFast(bitD3) == BIT_DStream_unfinished
            endSignal &= BIT_reloadDStreamFast(bitD4) == BIT_DStream_unfinished
            # #else
            HUF_DECODE_SYMBOLX2_2(op1, bitD1)
            HUF_DECODE_SYMBOLX2_2(op2, bitD2)
            HUF_DECODE_SYMBOLX2_2(op3, bitD3)
            HUF_DECODE_SYMBOLX2_2(op4, bitD4)
            HUF_DECODE_SYMBOLX2_1(op1, bitD1)
            HUF_DECODE_SYMBOLX2_1(op2, bitD2)
            HUF_DECODE_SYMBOLX2_1(op3, bitD3)
            HUF_DECODE_SYMBOLX2_1(op4, bitD4)
            HUF_DECODE_SYMBOLX2_2(op1, bitD1)
            HUF_DECODE_SYMBOLX2_2(op2, bitD2)
            HUF_DECODE_SYMBOLX2_2(op3, bitD3)
            HUF_DECODE_SYMBOLX2_2(op4, bitD4)
            HUF_DECODE_SYMBOLX2_0(op1, bitD1)
            HUF_DECODE_SYMBOLX2_0(op2, bitD2)
            HUF_DECODE_SYMBOLX2_0(op3, bitD3)
            HUF_DECODE_SYMBOLX2_0(op4, bitD4)
            endSignal = LIKELY((BIT_reloadDStreamFast(bitD1) == BIT_DStream_unfinished) & (BIT_reloadDStreamFast(bitD2) == BIT_DStream_unfinished) & (BIT_reloadDStreamFast(bitD3) == BIT_DStream_unfinished) & (BIT_reloadDStreamFast(bitD4) == BIT_DStream_unfinished))
            # #endif

    # check corruption
    if op1 > opStart2:
        return ERROR(corruption_detected)
    if op2 > opStart3:
        return ERROR(corruption_detected)
    if op3 > opStart4:
        return ERROR(corruption_detected)
    # note : op4 already verified within main loop

    # finish bitStreams one by one
    HUF_decodeStreamX2(op1, bitD1, opStart2, dt, dtLog)
    HUF_decodeStreamX2(op2, bitD2, opStart3, dt, dtLog)
    HUF_decodeStreamX2(op3, bitD3, opStart4, dt, dtLog)
    HUF_decodeStreamX2(op4, bitD4, oend, dt, dtLog)

    # check
    { U32 const endCheck = BIT_endOfDStream(bitD1) & BIT_endOfDStream(bitD2) & BIT_endOfDStream(bitD3) & BIT_endOfDStream(bitD4)
    if not endCheck:
        return ERROR(corruption_detected)
        }

    # decoded size
    return dstSize

# #if HUF_NEED_BMI2_FUNCTION
BMI2_TARGET_ATTRIBUTE: "static" = None
def HUF_decompress4X2_usingDTable_internal_bmi2(dst, dstSize, cSrc, cSrcSize, DTable) -> "size_t":
    return HUF_decompress4X2_usingDTable_internal_body(dst, dstSize, cSrc, cSrcSize, DTable)
# #else
HUF_decompress4X2_usingDTable_internal_bmi2 = HUF_decompress4X2_usingDTable_internal_default
# #endif

static
def HUF_decompress4X2_usingDTable_internal_default(dst, dstSize, cSrc, cSrcSize, DTable) -> "size_t":
    return HUF_decompress4X2_usingDTable_internal_body(dst, dstSize, cSrc, cSrcSize, DTable)

# #if ZSTD_ENABLE_ASM_X86_64_BMI2

HUF_ASM_DECL void HUF_decompress4X2_usingDTable_internal_fast_asm_loop(HUF_DecompressFastArgs* args) ZSTDLIB_HIDDEN

# #endif

HUF_FAST_BMI2_ATTRS: "static" = None
def HUF_decompress4X2_usingDTable_internal_fast_c_loop(args) -> None:
    bits = [None] * 4  # was U64[4]
    BYTE const* ip[4]
    op = [None] * 4  # was BYTE[4]
    oend = [None] * 4  # was BYTE[4]
    HUF_DEltX2 const* const dtable = (HUF_DEltX2 const*)args.dt
    BYTE const* const ilowest = args.ilowest

    # Copy the arguments to local registers.
    ZSTD_memcpy(bits, args.bits, len(bits))
    ZSTD_memcpy((ip), args.ip, len(ip))
    ZSTD_memcpy(op, args.op, len(op))

    oend[0] = op[1]
    oend[1] = op[2]
    oend[2] = op[3]
    oend[3] = args.oend

    assert(MEM_isLittleEndian())
    assert(not MEM_32bits())

    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        olimit: "BYTE" = None
        stream: "int" = None

        # Assert loop preconditions
        # #ifndef NDEBUG
        for stream in range(0, 4):
            assert(op[stream] <= oend[stream])
            assert(ip[stream] >= ilowest)
        # #endif
        # Compute olimit
        if True:  # scoped block (python does not have those, so here is an if)
            # Each loop does 5 table lookups for each of the 4 streams.
            # Each table lookup consumes up to 11 bits of input, and produces
            # up to 2 bytes of output.
            # We can consume up to 7 bytes of input per iteration per stream.
            # We also know that each input pointer is >= ip[0]. So we can run
            # iters loops before running out of input.
            iters = (ip[0] - ilowest) / 7
            # Each iteration can produce up to 10 bytes of output per stream.
            # Each output stream my advance at different rates. So take the
            # minimum number of safe iterations among all the output streams.
            for stream in range(0, 4):
                size_t const oiters = (oend[stream] - op[stream]) / 10
                iters = MIN(iters, oiters)

            # Each iteration produces at least 5 output symbols. So until
            # op[3] crosses olimit, we know we haven't executed iters
            # iterations yet. This saves us maintaining an iters counter,
            # at the expense of computing the remaining # of iterations
            # more frequently.
            olimit = op[3] + (iters * 5)

            # Exit the fast decoding loop once we reach the end.
            if op[3] == olimit:
                break

            # Exit the decoding loop if any input pointer has crossed the
            # previous one. This indicates corruption, and a precondition
            # to our loop is that ip[i] >= ip[0].
            for stream in range(1, 4):
                if ip[stream] < ip[stream - 1]:
                    raise GotoError('_out')  # python does not do goto. we are sorry.

        # #ifndef NDEBUG
        for stream in range(1, 4):
            assert(ip[stream] >= ip[stream - 1])
        # #endif

        HUF_4X2_DECODE_SYMBOL = lambda _stream, _decode3: None
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            { \
        if (_decode3) or (_stream) != 3:
            { \
        U64 const index = bits[(_stream)] >> 53; \
        size_t const entry = MEM_readLE32(dtable[index]); \
        MEM_write16(op[(_stream)], entry); \
        bits[(_stream)] <<= (entry >> 16) & 0x3F; \
        op[(_stream)] += entry >> 24; \
    \
while 0:

    HUF_5X2_RELOAD_STREAM = lambda _stream, _decode3: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { \
if _decode3:
    def HUF_4X2_DECODE_SYMBOL(): ...
    \
{ \
U64 const ctz = ZSTD_countTrailingZeros64(bits[(_stream)]); \
U64 const nbBits = ctz & 7
\
U64 const nbBytes = ctz >> 3
\
ip[(_stream)] -= nbBytes; \
bits[(_stream)] = MEM_read64(ip[(_stream)]) | 1; \
bits[(_stream)] <<= nbBits; \
\
while 0:

    # #if defined(__aarch64__)
    HUF_4X2_4WAY = 1
    # #else
    HUF_4X2_4WAY = 0
    # #endif
    HUF_4X2_3WAY = not HUF_4X2_4WAY

    # Manually unroll the loop because compilers don't consistently
    # unroll the inner loops, which destroys performance.
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        # Decode 5 symbols from each of the first 3 or 4 streams.
        # In the 3-way case the final stream will be decoded during
        # the reload phase to reduce register pressure.
        HUF_4X_FOR_EACH_STREAM_WITH_VAR(HUF_4X2_DECODE_SYMBOL, HUF_4X2_4WAY)
        HUF_4X_FOR_EACH_STREAM_WITH_VAR(HUF_4X2_DECODE_SYMBOL, HUF_4X2_4WAY)
        HUF_4X_FOR_EACH_STREAM_WITH_VAR(HUF_4X2_DECODE_SYMBOL, HUF_4X2_4WAY)
        HUF_4X_FOR_EACH_STREAM_WITH_VAR(HUF_4X2_DECODE_SYMBOL, HUF_4X2_4WAY)
        HUF_4X_FOR_EACH_STREAM_WITH_VAR(HUF_4X2_DECODE_SYMBOL, HUF_4X2_4WAY)

        # In the 3-way case decode one symbol from the final stream.
        HUF_4X2_DECODE_SYMBOL(3, HUF_4X2_3WAY)

        # In the 3-way case decode 4 symbols from the final stream &
        # reload bitstreams. The final stream is reloaded last, meaning
        # that all 5 symbols are decoded from the final stream before
        # it is reloaded.
        HUF_4X_FOR_EACH_STREAM_WITH_VAR(HUF_5X2_RELOAD_STREAM, HUF_4X2_3WAY)
if not (op[3] < olimit): break  # end of do-while

# #undef HUF_4X2_DECODE_SYMBOL
# #undef HUF_5X2_RELOAD_STREAM

_out:
    pass  # TODO(snake): port the rest of this

# Save the final values of each of the state variables back to args.
def ZSTD_memcpy(bits): ...
def ZSTD_memcpy(ip): ...
def ZSTD_memcpy(op): ...


size_t: "HUF_FAST_BMI2_ATTRS" = None
def HUF_decompress4X2_usingDTable_internal_fast(dst, dstSize, cSrc, cSrcSize, DTable, loopFn):
    void const* dt = DTable + 1
    const BYTE* const ilowest = cSrc
    BYTE* const oend = ZSTD_maybeNullPtrAdd(dst, dstSize)
    args: "HUF_DecompressFastArgs" = None
        size_t const ret = HUF_DecompressFastArgs_init(args, dst, dstSize, cSrc, cSrcSize, DTable)
        FORWARD_IF_ERROR(ret, "Failed to init asm args")
        if ret == 0:
            return 0

    assert(args.ip[0] >= args.ilowest)
    loopFn(args)

    # note : op4 already verified within main loop
    assert(args.ip[0] >= ilowest)
    assert(args.ip[1] >= ilowest)
    assert(args.ip[2] >= ilowest)
    assert(args.ip[3] >= ilowest)
    assert(args.op[3] <= oend)

    assert(ilowest == args.ilowest)
    assert(ilowest + 6 == args.iend[0])
    ilowest

    # finish bitStreams one by one
    if True:  # scoped block (python does not have those, so here is an if)
        size_t const segmentSize = (dstSize+3) / 4
        segmentEnd = dst
        i: "int" = None
        for i in range(0, 4):
            bit: "BIT_DStream_t" = None
            if segmentSize <= (oend - segmentEnd):
                segmentEnd += segmentSize
            else:
                segmentEnd = oend
            FORWARD_IF_ERROR(HUF_initRemainingDStream(bit, args, i, segmentEnd), "corruption")
            args.op[i] += HUF_decodeStreamX2(args.op[i], bit, segmentEnd, (HUF_DEltX2 const*)dt, HUF_DECODER_FAST_TABLELOG)
            if args.op[i] != segmentEnd:
                return ERROR(corruption_detected)

    # decoded size
    return dstSize

def HUF_decompress4X2_usingDTable_internal(dst, dstSize, cSrc, cSrcSize, DTable, flags) -> "size_t":
    fallbackFn = HUF_decompress4X2_usingDTable_internal_default
    loopFn = HUF_decompress4X2_usingDTable_internal_fast_c_loop

    if ZSTD_USE_BMI2(flags & HUF_flags_bmi2):
        fallbackFn = HUF_decompress4X2_usingDTable_internal_bmi2
        # #if ZSTD_ENABLE_ASM_X86_64_BMI2
        if not (flags & HUF_flags_disableAsm):
            loopFn = HUF_decompress4X2_usingDTable_internal_fast_asm_loop
        # #endif
    elif DYNAMIC_BMI2:
        return fallbackFn(dst, dstSize, cSrc, cSrcSize, DTable)

    # #if ZSTD_ENABLE_ASM_X86_64_BMI2 && defined(__BMI2__)
    if not (flags & HUF_flags_disableAsm):
        loopFn = HUF_decompress4X2_usingDTable_internal_fast_asm_loop
    # #endif

    if HUF_ENABLE_FAST_DECODE and not (flags & HUF_flags_disableFast):
        size_t const ret = HUF_decompress4X2_usingDTable_internal_fast(dst, dstSize, cSrc, cSrcSize, DTable, loopFn)
        if ret != 0:
            return ret
    return fallbackFn(dst, dstSize, cSrc, cSrcSize, DTable)

def HUF_DGEN(arg0):

    def HUF_decompress1X2_DCtx_wksp(DCtx, dst, dstSize, cSrc, cSrcSize, workSpace, wkspSize, flags) -> "size_t":
        ip = cSrc

        size_t const hSize = HUF_readDTableX2_wksp(DCtx, cSrc, cSrcSize, workSpace, wkspSize, flags)
        if HUF_isError(hSize):
            return hSize
        if hSize >= cSrcSize:
            return ERROR(srcSize_wrong)
        ip += hSize
        cSrcSize -= hSize

        return HUF_decompress1X2_usingDTable_internal(dst, dstSize, ip, cSrcSize, DCtx, flags)

def HUF_decompress4X2_DCtx_wksp(dctx, dst, dstSize, cSrc, cSrcSize, workSpace, wkspSize, flags) -> "size_t":
    ip = cSrc

    hSize = HUF_readDTableX2_wksp(dctx, cSrc, cSrcSize, workSpace, wkspSize, flags)
    if HUF_isError(hSize):
        return hSize
    if hSize >= cSrcSize:
        return ERROR(srcSize_wrong)
    ip += hSize
    cSrcSize -= hSize

    return HUF_decompress4X2_usingDTable_internal(dst, dstSize, ip, cSrcSize, dctx, flags)

# #endif /* HUF_FORCE_DECOMPRESS_X1 */


# 
# Universal decompression selectors
# 


# #if !defined(HUF_FORCE_DECOMPRESS_X1) && !defined(HUF_FORCE_DECOMPRESS_X2)
# typedef struct
static const algo_time_t algoTime[16 /* Quantization */][2 /* single, double */] =
    # single, double, quad
# #endif

# HUF_selectDecoder() :
# Tells which decoder is likely to decode faster,
# based on a set of pre-computed metrics.
# @return : 0==HUF_decompress4X1, 1==HUF_decompress4X2 .
# Assumption : 0 < dstSize <= 128 KB
def HUF_selectDecoder(dstSize, cSrcSize) -> "U32":
    assert(dstSize > 0)
    assert(dstSize <= 128*1024)
    # #if defined(HUF_FORCE_DECOMPRESS_X1)
    dstSize
    cSrcSize
    return 0
    # #elif defined(HUF_FORCE_DECOMPRESS_X2)
    dstSize
    cSrcSize
    return 1
    # #else
    # decoder timing evaluation
    { U32 const Q = (cSrcSize >= dstSize) ? 15 : (cSrcSize * 16 / dstSize); /* Q < 16 */
    U32 const D256 = (dstSize >> 8)
    U32 const DTime0 = algoTime[Q][0].tableTime + (algoTime[Q][0].decode256Time * D256)
    DTime1 = algoTime[Q][1].tableTime + (algoTime[Q][1].decode256Time * D256)
    DTime1 += DTime1 >> 5
    /* small advantage to algorithm using less memory, to reduce cache eviction */
    return DTime1 < DTime0
# #endif

def HUF_decompress1X_DCtx_wksp(dctx, dst, dstSize, cSrc, cSrcSize, workSpace, wkspSize, flags) -> "size_t":
    # validation checks
    if dstSize == 0:
        return ERROR(dstSize_tooSmall)
    if cSrcSize > dstSize:
        return ERROR(corruption_detected)
        /* invalid */
    if cSrcSize == dstSize:
        ZSTD_memcpy(dst, cSrc, dstSize)
        return dstSize
    if cSrcSize == 1:
        ZSTD_memset(dst, *cSrc, dstSize)
        return dstSize

    { U32 const algoNb = HUF_selectDecoder(dstSize, cSrcSize)
    # #if defined(HUF_FORCE_DECOMPRESS_X1)
    algoNb
    assert(algoNb == 0)
    return HUF_decompress1X1_DCtx_wksp(dctx, dst, dstSize, cSrc, cSrcSize, workSpace, wkspSize, flags)
    # #elif defined(HUF_FORCE_DECOMPRESS_X2)
    algoNb
    assert(algoNb == 1)
    return HUF_decompress1X2_DCtx_wksp(dctx, dst, dstSize, cSrc, cSrcSize, workSpace, wkspSize, flags)
    # #else
    return algoNb ? HUF_decompress1X2_DCtx_wksp(dctx, dst, dstSize, cSrc, cSrcSize, workSpace, wkspSize, flags):
        pass  # TODO(snake): port the rest of this
    HUF_decompress1X1_DCtx_wksp(dctx, dst, dstSize, cSrc, cSrcSize, workSpace, wkspSize, flags)
    # #endif


def HUF_decompress1X_usingDTable(dst, maxDstSize, cSrc, cSrcSize, DTable, flags) -> "size_t":
    DTableDesc const dtd = HUF_getDTableDesc(DTable)
    # #if defined(HUF_FORCE_DECOMPRESS_X1)
    dtd
    assert(dtd.tableType == 0)
    return HUF_decompress1X1_usingDTable_internal(dst, maxDstSize, cSrc, cSrcSize, DTable, flags)
    # #elif defined(HUF_FORCE_DECOMPRESS_X2)
    dtd
    assert(dtd.tableType == 1)
    return HUF_decompress1X2_usingDTable_internal(dst, maxDstSize, cSrc, cSrcSize, DTable, flags)
    # #else
    return dtd.tableType ? HUF_decompress1X2_usingDTable_internal(dst, maxDstSize, cSrc, cSrcSize, DTable, flags) :
        pass  # TODO(snake): port the rest of this
    HUF_decompress1X1_usingDTable_internal(dst, maxDstSize, cSrc, cSrcSize, DTable, flags)
    # #endif

# #ifndef HUF_FORCE_DECOMPRESS_X2
def HUF_decompress1X1_DCtx_wksp(dctx, dst, dstSize, cSrc, cSrcSize, workSpace, wkspSize, flags) -> "size_t":
    ip = cSrc

    size_t const hSize = HUF_readDTableX1_wksp(dctx, cSrc, cSrcSize, workSpace, wkspSize, flags)
    if HUF_isError(hSize):
        return hSize
    if hSize >= cSrcSize:
        return ERROR(srcSize_wrong)
    ip += hSize
    cSrcSize -= hSize

    return HUF_decompress1X1_usingDTable_internal(dst, dstSize, ip, cSrcSize, dctx, flags)
# #endif

def HUF_decompress4X_usingDTable(dst, maxDstSize, cSrc, cSrcSize, DTable, flags) -> "size_t":
    DTableDesc const dtd = HUF_getDTableDesc(DTable)
    # #if defined(HUF_FORCE_DECOMPRESS_X1)
    dtd
    assert(dtd.tableType == 0)
    return HUF_decompress4X1_usingDTable_internal(dst, maxDstSize, cSrc, cSrcSize, DTable, flags)
    # #elif defined(HUF_FORCE_DECOMPRESS_X2)
    dtd
    assert(dtd.tableType == 1)
    return HUF_decompress4X2_usingDTable_internal(dst, maxDstSize, cSrc, cSrcSize, DTable, flags)
    # #else
    return dtd.tableType ? HUF_decompress4X2_usingDTable_internal(dst, maxDstSize, cSrc, cSrcSize, DTable, flags) :
        pass  # TODO(snake): port the rest of this
    HUF_decompress4X1_usingDTable_internal(dst, maxDstSize, cSrc, cSrcSize, DTable, flags)
    # #endif

def HUF_decompress4X_hufOnly_wksp(dctx, dst, dstSize, cSrc, cSrcSize, workSpace, wkspSize, flags) -> "size_t":
    # validation checks
    if dstSize == 0:
        return ERROR(dstSize_tooSmall)
    if cSrcSize == 0:
        return ERROR(corruption_detected)

    { U32 const algoNb = HUF_selectDecoder(dstSize, cSrcSize)
    # #if defined(HUF_FORCE_DECOMPRESS_X1)
    algoNb
    assert(algoNb == 0)
    return HUF_decompress4X1_DCtx_wksp(dctx, dst, dstSize, cSrc, cSrcSize, workSpace, wkspSize, flags)
    # #elif defined(HUF_FORCE_DECOMPRESS_X2)
    algoNb
    assert(algoNb == 1)
    return HUF_decompress4X2_DCtx_wksp(dctx, dst, dstSize, cSrc, cSrcSize, workSpace, wkspSize, flags)
    # #else
    return algoNb ? HUF_decompress4X2_DCtx_wksp(dctx, dst, dstSize, cSrc, cSrcSize, workSpace, wkspSize, flags) :
        pass  # TODO(snake): port the rest of this
    HUF_decompress4X1_DCtx_wksp(dctx, dst, dstSize, cSrc, cSrcSize, workSpace, wkspSize, flags)
    # #endif
