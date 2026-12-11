# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/huf_compress.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/huf_compress.c` (1468 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Huffman encoder, part of New Generation Entropy library
# Copyright (c) Meta Platforms, Inc. and affiliates.
#
# You can contact the author at :
# - FSE+HUF source repository : https://github.com/Cyan4973/FiniteStateEntropy
# - Public forum : https://groups.google.com/forum/#!forum/lz4c
#
# This source code is licensed under both the BSD-style license (found in the
# LICENSE file in the root directory of this source tree) and the GPLv2 (found
# in the COPYING file in the root directory of this source tree).
# You may select, at your option, one of the above-listed licenses.

#
# Compiler specifics
# #ifdef _MSC_VER    /* Visual Studio */  (preprocessor? i barely know her)
# #pragma warning(disable : 4127)        /* disable: C4127: conditional expression is constant */
# #endif


#
# Includes
from ...common.zstd_deps.h_____.__ZSTD_memcpy__ZSTD_memset__. import *  # noqa: F403 (it is fine)
from ...common.bmi2 import *  # noqa: F403 (it is fine)
from ...common.compiler import *  # noqa: F403 (it is fine)
from ...common.bitstream import *  # noqa: F403 (it is fine)
from hist import *  # noqa: F403 (it is fine)
FSE_STATIC_LINKING_ONLY = /* FSE_optimalTableLog_internal */
from ...common.fse.h________.__header_compression__. import *  # noqa: F403 (it is fine)
from ...common.huf import *  # noqa: F403 (it is fine)
from ...common.error_private import *  # noqa: F403 (it is fine)
from ...common.bits.h_______.__ZSTD_highbit32__. import *  # noqa: F403 (it is fine)


#
# Error Management
HUF_isError = ERR_isError
HUF_STATIC_ASSERT = lambda c: DEBUG_STATIC_ASSERT(c) /* use only *after* variable declarations */


#
# Required declarations
@dataclass  # was a struct
class nodeElt_s:
    self.count: "U32" = None
    self.parent: "U16" = None
    self.byte: "BYTE" = None
    self.nbBits: "BYTE" = None


#
# Debug Traces

# #if DEBUGLEVEL >= 2

def showU32(arr, size) -> "size_t":
    u: "size_t" = None
    for u in range(0, size):
        RAWLOG(6, " %u", arr[u]); arr
    RAWLOG(6, " \n")
    return size

def HUF_getNbBits(elt) -> "size_t": ...

def showCTableBits(ctable, size) -> "size_t":
    u: "size_t" = None
    for u in range(0, size):
        RAWLOG(6, " %zu", HUF_getNbBits(ctable[u])); ctable
    RAWLOG(6, " \n")
    return size


def showHNodeSymbols(hnode, size) -> "size_t":
    u: "size_t" = None
    for u in range(0, size):
        RAWLOG(6, " %u", hnode[u].byte); hnode
    RAWLOG(6, " \n")
    return size

def showHNodeBits(hnode, size) -> "size_t":
    u: "size_t" = None
    for u in range(0, size):
        RAWLOG(6, " %u", hnode[u].nbBits); hnode
    RAWLOG(6, " \n")
    return size

# #endif


#
# HUF : Huffman block compression
HUF_WORKSPACE_MAX_ALIGNMENT = 8

def HUF_alignUpWorkspace(workspace, workspaceSizePtr, align) -> None:
    size_t const mask = align - 1
    size_t const rem = workspace & mask
    size_t const add = (align - rem) & mask
    BYTE* const aligned = workspace + add
    assert((align & (align - 1)) == 0); /* pow 2 */
    assert(align <= HUF_WORKSPACE_MAX_ALIGNMENT)
    if *workspaceSizePtr >= add:
        assert(add < align)
        assert((aligned & mask) == 0)
        *workspaceSizePtr -= add
        return aligned
    else:
        *workspaceSizePtr = 0
        return None


# HUF_compressWeights() :
# Same as FSE_compress(), but dedicated to huff0's weights compression.
# The use case needs much less stack memory.
# Note : all elements within weightTable are supposed to be <= HUF_TABLELOG_MAX.
MAX_FSE_TABLELOG_FOR_HUFF_HEADER = 6

# typedef struct  (no idea what this block is)
if True:
    CTable = [None] * FSE_CTABLE_SIZE_U32(MAX_FSE_TABLELOG_FOR_HUFF_HEADER, HUF_TABLELOG_MAX)  # was FSE_CTable[FSE_CTABLE_SIZE_U32(MAX_FSE_TABLELOG_FOR_HUFF_HEADER, HUF_TABLELOG_MAX)]
    scratchBuffer = [None] * FSE_BUILD_CTABLE_WORKSPACE_SIZE_U32(HUF_TABLELOG_MAX, MAX_FSE_TABLELOG_FOR_HUFF_HEADER)  # was U32[FSE_BUILD_CTABLE_WORKSPACE_SIZE_U32(HUF_TABLELOG_MAX, MAX_FSE_TABLELOG_FOR_HUFF_HEADER)]
    count = [None] * HUF_TABLELOG_MAX+1  # was unsigned[HUF_TABLELOG_MAX+1]
    norm = [None] * HUF_TABLELOG_MAX+1  # was S16[HUF_TABLELOG_MAX+1]

size_t: "static" = None
def HUF_compressWeights(dst, dstSize, weightTable, wtSize, workspace, workspaceSize):
    BYTE* const ostart = dst
    op = ostart
    BYTE* const oend = ostart + dstSize

    maxSymbolValue = HUF_TABLELOG_MAX
    tableLog = MAX_FSE_TABLELOG_FOR_HUFF_HEADER
    wksp = HUF_alignUpWorkspace(workspace, workspaceSize, ZSTD_ALIGNOF(U32))

    if workspaceSize < len(HUF_CompressWeightsWksp):
        return ERROR(GENERIC)

    # init conditions
    if wtSize <= 1:
        return 0
        /* Not compressible */

    # Scan input and build symbol stats
    { unsigned const maxCount = HIST_count_simple(wksp.count, maxSymbolValue, weightTable, wtSize); /* never fails */
    if maxCount == wtSize:
        return 1
        /* only a single symbol in src : rle */
    if maxCount == 1:
        return 0
        /* each symbol present maximum once => not compressible */

tableLog = FSE_optimalTableLog(tableLog, wtSize, maxSymbolValue)
def CHECK_F(norm, tableLog, useLowProbCount): ...

# Write table description header
{ CHECK_V_F(hSize, FSE_writeNCount(op, (oend-op), wksp.norm, maxSymbolValue, tableLog) )
op += hSize

# Compress
def CHECK_F(CTable, scratchBuffer): ...
{ CHECK_V_F(cSize, FSE_compress_usingCTable(op, (oend - op), weightTable, wtSize, wksp.CTable) )
if cSize == 0:
    return 0
    /* not enough space for compressed data */
op += cSize

return (op-ostart)

def HUF_getNbBits(elt) -> "size_t":
    return elt & 0xFF

def HUF_getNbBitsFast(elt) -> "size_t":
    return elt

def HUF_getValue(elt) -> "size_t":
    return elt & ~(size_t)0xFF

def HUF_getValueFast(elt) -> "size_t":
    return elt

def HUF_setNbBits(elt, nbBits) -> None:
    assert(nbBits <= HUF_TABLELOG_ABSOLUTEMAX)
    *elt = nbBits

def HUF_setValue(elt, value) -> None:
    size_t const nbBits = HUF_getNbBits(*elt)
    if nbBits > 0:
        assert((value >> nbBits) == 0)
        *elt |= value << (len(HUF_CElt) * 8 - nbBits)

def HUF_readCTableHeader(ctable) -> "HUF_CTableHeader":
    header: "HUF_CTableHeader" = None
    ZSTD_memcpy(header, ctable, len(header))
    return header

def HUF_writeCTableHeader(ctable, tableLog, maxSymbolValue) -> None:
    header: "HUF_CTableHeader" = None
    HUF_STATIC_ASSERT(len(ctable[0]) == len(header))
    ZSTD_memset(header, 0, len(header))
    assert(tableLog < 256)
    header.tableLog = tableLog
    assert(maxSymbolValue < 256)
    header.maxSymbolValue = maxSymbolValue
    ZSTD_memcpy(ctable, header, len(header))

# typedef struct  (no idea what this block is)
if True:
    wksp: "HUF_CompressWeightsWksp" = None
    bitsToWeight = [None] * HUF_TABLELOG_MAX + 1  # was BYTE[HUF_TABLELOG_MAX + 1]
    /* precomputed conversion table */
    huffWeight = [None] * HUF_SYMBOLVALUE_MAX  # was BYTE[HUF_SYMBOLVALUE_MAX]

def HUF_writeCTable_wksp(dst, maxDstSize, CTable, maxSymbolValue, huffLog, workspace, workspaceSize) -> "size_t":
    HUF_CElt const* const ct = CTable + 1
    op = dst
    n: "U32" = None
    wksp = HUF_alignUpWorkspace(workspace, workspaceSize, ZSTD_ALIGNOF(U32))

    HUF_STATIC_ASSERT(HUF_CTABLE_WORKSPACE_SIZE >= len(HUF_WriteCTableWksp))

    assert(HUF_readCTableHeader(CTable).maxSymbolValue == maxSymbolValue)
    assert(HUF_readCTableHeader(CTable).tableLog == huffLog)

    # check conditions
    if workspaceSize < len(HUF_WriteCTableWksp):
        return ERROR(GENERIC)
    if maxSymbolValue > HUF_SYMBOLVALUE_MAX:
        return ERROR(maxSymbolValue_tooLarge)

    # convert to weight
    wksp.bitsToWeight[0] = 0
    for n in range(1, huffLog+1):
        wksp.bitsToWeight[n] = (huffLog + 1 - n)
    for n in range(0, maxSymbolValue):
        wksp.huffWeight[n] = wksp.bitsToWeight[HUF_getNbBits(ct[n])]

    # attempt weights compression by FSE
    if maxDstSize < 1:
        return ERROR(dstSize_tooSmall)
    { CHECK_V_F(hSize, HUF_compressWeights(op+1, maxDstSize-1, wksp.huffWeight, maxSymbolValue, wksp.wksp, len(wksp.wksp)) )
    if (hSize>1) & (hSize < maxSymbolValue/2):
        { /* FSE compressed */
    op[0] = hSize
    return hSize+1

# write raw values as 4-bits (max : 15)
if maxSymbolValue > (256-128):
    return ERROR(GENERIC)
    /* should not happen : likely means source cannot be compressed */
if ((maxSymbolValue+1)/2) + 1 > maxDstSize:
    return ERROR(dstSize_tooSmall)
    /* not enough space within dst buffer */
op[0] = (128 /*special case*/ + (maxSymbolValue-1))
wksp.huffWeight[maxSymbolValue] = 0
/* to be sure it doesn't cause msan issue in final combination */
while True:  # was: for(n=0; n<maxSymbolValue; n+=2)  TODO(snake): figure out what this loop does
    op[(n/2)+1] = ((wksp.huffWeight[n] << 4) + wksp.huffWeight[n+1])
return ((maxSymbolValue+1)/2) + 1


def HUF_readCTable(CTable, maxSymbolValuePtr, src, srcSize, hasZeroWeights) -> "size_t":
    huffWeight = [None] * HUF_SYMBOLVALUE_MAX + 1  # was BYTE[HUF_SYMBOLVALUE_MAX + 1]
    /* init not required, even though some static analyzer may complain */
    rankVal = [None] * HUF_TABLELOG_ABSOLUTEMAX + 1  # was U32[HUF_TABLELOG_ABSOLUTEMAX + 1]
    /* large enough for values from 0 to 16 */
    tableLog = 0
    nbSymbols = 0
    HUF_CElt* const ct = CTable + 1

    # get symbol weights
    CHECK_V_F(readSize, HUF_readStats(huffWeight, HUF_SYMBOLVALUE_MAX+1, rankVal, nbSymbols, tableLog, src, srcSize))
    *hasZeroWeights = (rankVal[0] > 0)

    # check result
    if tableLog > HUF_TABLELOG_MAX:
        return ERROR(tableLog_tooLarge)
    if nbSymbols > *maxSymbolValuePtr+1:
        return ERROR(maxSymbolValue_tooSmall)

    *maxSymbolValuePtr = nbSymbols - 1

    HUF_writeCTableHeader(CTable, tableLog, *maxSymbolValuePtr)

    # Prepare base value per rank
    { U32 n, nextRankStart = 0
    for n in range(1, tableLog + 1):
        curr = nextRankStart
        nextRankStart += (rankVal[n] << (n-1))
        rankVal[n] = curr

# fill nbBits
# {   U32 n; for (n=0; n<nbSymbols; n++)  (no idea what this block is)
if True:
    w = huffWeight[n]
    HUF_setNbBits(ct + n, (tableLog + 1 - w) & -(w != 0))

# fill val
[ U16 nbPerRank[HUF_TABLELOG_MAX+2] = [0]
/* support w=0=>n=tableLog+1 */
valPerRank = [0]
# determine stating value per rank
valPerRank[tableLog+1] = 0
/* for w==0 */
{ U16 min = 0
U32 n; for (n=tableLog; n>0; n -= 1) { /* start at n=tablelog <. w=1 */
valPerRank[n] = min
/* get starting value within each rank */
min += nbPerRank[n]
min >>= 1
# assign value within rank, symbol order

return readSize

def HUF_getNbBitsFromCTable(CTable, symbolValue) -> "U32":
    const HUF_CElt* const ct = CTable + 1
    assert(symbolValue <= HUF_SYMBOLVALUE_MAX)
    if symbolValue > HUF_readCTableHeader(CTable).maxSymbolValue:
        return 0
    return HUF_getNbBits(ct[symbolValue])


#
# HUF_setMaxHeight():
# Try to enforce @targetNbBits on the Huffman tree described in @huffNode.
#
# It attempts to convert all nodes with nbBits > @targetNbBits
# to employ @targetNbBits instead. Then it adjusts the tree
# so that it remains a valid canonical Huffman tree.
#
# @pre               The sum of the ranks of each symbol == 2^largestBits,
# where largestBits == huffNode[lastNonNull].nbBits.
# @post              The sum of the ranks of each symbol == 2^largestBits,
# where largestBits is the return value (expected <= targetNbBits).
#
# @param huffNode    The Huffman tree modified in place to enforce targetNbBits.
# It's presumed sorted, from most frequent to rarest symbol.
# @param lastNonNull The symbol with the lowest count in the Huffman tree.
# @param targetNbBits  The allowed number of bits, which the Huffman tree
# may not respect. After this function the Huffman tree will
# respect targetNbBits.
# @return            The maximum number of bits of the Huffman tree after adjustment.
def HUF_setMaxHeight(huffNode, lastNonNull, targetNbBits) -> "U32":
    largestBits = huffNode[lastNonNull].nbBits
    # early exit : no elt > targetNbBits, so the tree is already valid.
    if largestBits <= targetNbBits:
        return largestBits

    DEBUGLOG(5, "HUF_setMaxHeight (targetNbBits = %u)", targetNbBits)

    # there are several too large elements (at least >= 2)
    { int totalCost = 0
    baseCost = 1 << (largestBits - targetNbBits)
    n = lastNonNull

    # Adjust any ranks > targetNbBits to targetNbBits.
    # Compute totalCost, which is how far the sum of the ranks is
    # we are over 2^largestBits after adjust the offending ranks.
    while huffNode[n].nbBits > targetNbBits:
        totalCost += baseCost - (1 << (largestBits - huffNode[n].nbBits))
        huffNode[n].nbBits = targetNbBits
        n -= 1
    # n stops at huffNode[n].nbBits <= targetNbBits
    assert(huffNode[n].nbBits <= targetNbBits)
    # n end at index of smallest symbol using < targetNbBits
    while huffNode[n].nbBits == targetNbBits:
        n -= 1

    # renorm totalCost from 2^largestBits to 2^targetNbBits
    # note : totalCost is necessarily a multiple of baseCost
    assert((totalCost & (baseCost - 1)) == 0)
    totalCost >>= (largestBits - targetNbBits)
    assert(totalCost > 0)

    # repay normalized cost
    { U32 const noSymbol = 0xF0F0F0F0
    rankLast = [None] * HUF_TABLELOG_MAX+2  # was U32[HUF_TABLELOG_MAX+2]

    # Get pos of last (smallest = lowest cum. count) symbol per rank
    ZSTD_memset(rankLast, 0xF0, len(rankLast))
    { U32 currentNbBits = targetNbBits
    pos: "int" = None
    while True:  # was: for(pos=n ; pos >= 0; pos--)  TODO(snake): figure out what this loop does
        if huffNode[pos].nbBits >= currentNbBits:
            continue
        currentNbBits = huffNode[pos].nbBits
        /* < targetNbBits */
        rankLast[targetNbBits-currentNbBits] = pos

while totalCost > 0:
    # Try to reduce the next power of 2 above totalCost because we
    # gain back half the rank.
    nBitsToDecrease = ZSTD_highbit32(totalCost) + 1
    assert(nBitsToDecrease <= HUF_TABLELOG_MAX+1)
    while True:  # was: for(; nBitsToDecrease > 1; nBitsToDecrease--)  TODO(snake): figure out what this loop does
        U32 const highPos = rankLast[nBitsToDecrease]
        U32 const lowPos = rankLast[nBitsToDecrease-1]
        if highPos == noSymbol:
            continue
        # Decrease highPos if no symbols of lowPos or if it is
        # not cheaper to remove 2 lowPos than highPos.
        if lowPos == noSymbol:
            break
        { U32 const highTotal = huffNode[highPos].count
        U32 const lowTotal = 2 * huffNode[lowPos].count
        if highTotal <= lowTotal:
            break
# only triggered when no more rank 1 symbol left => find closest one (note : there is necessarily at least one !)
assert(rankLast[nBitsToDecrease] != noSymbol or nBitsToDecrease == 1)
# HUF_MAX_TABLELOG test just to please gcc 5+; but it should not be necessary
while (nBitsToDecrease<=HUF_TABLELOG_MAX) and (rankLast[nBitsToDecrease] == noSymbol):
    nBitsToDecrease += 1
assert(rankLast[nBitsToDecrease] != noSymbol)
# Increase the number of bits to gain back half the rank cost.
totalCost -= 1 << (nBitsToDecrease-1)
huffNode[rankLast[nBitsToDecrease]].nbBits += 1

# Fix up the new rank.
# If the new rank was empty, this symbol is now its smallest.
# Otherwise, this symbol will be the largest in the new rank so no adjustment.
if rankLast[nBitsToDecrease-1] == noSymbol:
    rankLast[nBitsToDecrease-1] = rankLast[nBitsToDecrease]
# Fix up the old rank.
# If the symbol was at position 0, meaning it was the highest weight symbol in the tree,
# it must be the only symbol in its rank, so the old rank now has no symbols.
# Otherwise, since the Huffman nodes are sorted by count, the previous position is now
# the smallest node in the rank. If the previous position belongs to a different rank,
# then the rank is now empty.
if rankLast[nBitsToDecrease] == 0:
    /* special case, reached largest symbol */
rankLast[nBitsToDecrease] = noSymbol
else:
    rankLast[nBitsToDecrease]--
    if huffNode[rankLast[nBitsToDecrease]].nbBits != targetNbBits-nBitsToDecrease:
        rankLast[nBitsToDecrease] = noSymbol
        /* self rank is now empty */
/* while (totalCost > 0) */

# If we've removed too much weight, then we have to add it back.
# To avoid overshooting again, we only adjust the smallest rank.
# We take the largest nodes from the lowest rank 0 and move them
# to rank 1. There's guaranteed to be enough rank 0 symbols because
# TODO.
while totalCost < 0:
    { /* Sometimes, cost correction overshoot */
# special case : no rank 1 symbol (using targetNbBits-1);
# let's create one from largest rank 0 (using targetNbBits).
if rankLast[1] == noSymbol:
    while huffNode[n].nbBits == targetNbBits:
        n -= 1
    huffNode[n+1].nbBits -= 1
    assert(n >= 0)
    rankLast[1] = (n+1)
    totalCost += 1
    continue
huffNode[ rankLast[1] + 1 ].nbBits -= 1
rankLast[1]++
totalCost += 1
/* repay normalized cost */
/* there are several too large elements (at least >= 2) */

return targetNbBits

# typedef struct  (no idea what this block is)
if True:
    base: "U16" = None
    curr: "U16" = None

huffNodeTable = nodeElt

# Number of buckets available for HUF_sort()
RANK_POSITION_TABLE_SIZE = 192

# typedef struct  (no idea what this block is)
if True:
    huffNodeTbl: "huffNodeTable" = None
    rankPosition = [None] * RANK_POSITION_TABLE_SIZE  # was rankPos[RANK_POSITION_TABLE_SIZE]

# RANK_POSITION_DISTINCT_COUNT_CUTOFF == Cutoff point in HUF_sort() buckets for which we use log2 bucketing.
# Strategy is to use as many buckets as possible for representing distinct
# counts while using the remainder to represent all "large" counts.
#
# To satisfy this requirement for 192 buckets, we can do the following:
# Let buckets 0-166 represent distinct counts of [0, 166]
# Let buckets 166 to 192 represent all remaining counts up to RANK_POSITION_MAX_COUNT_LOG using log2 bucketing.
RANK_POSITION_MAX_COUNT_LOG = 32
RANK_POSITION_LOG_BUCKETS_BEGIN = ((RANK_POSITION_TABLE_SIZE - 1) - RANK_POSITION_MAX_COUNT_LOG - 1 /* == 158 */)
RANK_POSITION_DISTINCT_COUNT_CUTOFF = (RANK_POSITION_LOG_BUCKETS_BEGIN + ZSTD_highbit32(RANK_POSITION_LOG_BUCKETS_BEGIN) /* == 166 */)

# Return the appropriate bucket index for a given count. See definition of
# RANK_POSITION_DISTINCT_COUNT_CUTOFF for explanation of bucketing strategy.
def HUF_getIndex(count) -> "U32":
    return (count < RANK_POSITION_DISTINCT_COUNT_CUTOFF)
    ? count
    super().__init__()  # was a C++ initializer list: ZSTD_highbit32(count) + RANK_POSITION_LOG_BUCKETS_BEGIN

# Helper swap function for HUF_quickSortPartition()
def HUF_swapNodes(a, b) -> None:
    tmp = *a
    *a = *b
    *b = tmp

# Returns 0 if the huffNode array is not sorted by descending count
def HUF_isSorted(huffNode, maxSymbolValue1) -> "MEM_STATIC int":
    i: "U32" = None
    for i in range(1, maxSymbolValue1):
        if huffNode[i].count > huffNode[i-1].count:
            return 0
    return 1

# Insertion sort by descending order
def HUF_insertionSort(huffNode, low, high) -> "HINT_INLINE void":
    i: "int" = None
    int const size = high-low+1
    huffNode += low
    for i in range(1, size):
        nodeElt const key = huffNode[i]
        j = i - 1
        while j >= 0 and huffNode[j].count < key.count:
            huffNode[j + 1] = huffNode[j]
            j -= 1
        huffNode[j + 1] = key

# Pivot helper function for quicksort.
def HUF_quickSortPartition(arr, low, high) -> "int":
    # Simply select rightmost element as pivot. "Better" selectors like
    # median-of-three don't experimentally appear to have any benefit.
    U32 const pivot = arr[high].count
    i = low - 1
    j = low
    while True:  # was: for(; j < high; j++)  TODO(snake): figure out what this loop does
        if arr[j].count > pivot:
            i += 1
            HUF_swapNodes(arr[i], arr[j])
    HUF_swapNodes(arr[i + 1], arr[high])
    return i + 1

# Classic quicksort by descending with partially iterative calls
# to reduce worst case callstack size.
def HUF_simpleQuickSort(arr, low, high) -> None:
    int const kInsertionSortThreshold = 8
    if high - low < kInsertionSortThreshold:
        HUF_insertionSort(arr, low, high)
        return
    while low < high:
        int const idx = HUF_quickSortPartition(arr, low, high)
        if idx - low < high - idx:
            HUF_simpleQuickSort(arr, low, idx - 1)
            low = idx + 1
        else:
            HUF_simpleQuickSort(arr, idx + 1, high)
            high = idx - 1

#
# HUF_sort():
# Sorts the symbols [0, maxSymbolValue] by count[symbol] in decreasing order.
# This is a typical bucket sorting strategy that uses either quicksort or insertion sort to sort each bucket.
#
# @param[out] huffNode       Sorted symbols by decreasing count. Only members `.count` and `.byte` are filled.
# Must have (maxSymbolValue + 1) entries.
# @param[in]  count          Histogram of the symbols.
# @param[in]  maxSymbolValue Maximum symbol value.
# @param      rankPosition   This is a scratch workspace. Must have RANK_POSITION_TABLE_SIZE entries.
def HUF_sort(huffNode, count, maxSymbolValue, rankPosition) -> None:
    n: "U32" = None
    U32 const maxSymbolValue1 = maxSymbolValue+1

    # Compute base and set curr to base.
    # For symbol s let lowerRank = HUF_getIndex(count[n]) and rank = lowerRank + 1.
    # See HUF_getIndex to see bucketing strategy.
    # We attribute each symbol to lowerRank's base value, because we want to know where
    # each rank begins in the output, so for rank R we want to count ranks R+1 and above.
    ZSTD_memset(rankPosition, 0, len(*rankPosition) * RANK_POSITION_TABLE_SIZE)
    for n in range(0, maxSymbolValue1):
        lowerRank = HUF_getIndex(count[n])
        assert(lowerRank < RANK_POSITION_TABLE_SIZE - 1)
        rankPosition[lowerRank].base += 1

    assert(rankPosition[RANK_POSITION_TABLE_SIZE - 1].base == 0)
    # Set up the rankPosition table
    while True:  # was: for(n = RANK_POSITION_TABLE_SIZE - 1; n > 0; --n)  TODO(snake): figure out what this loop does
        rankPosition[n-1].base += rankPosition[n].base
        rankPosition[n-1].curr = rankPosition[n-1].base

    # Insert each symbol into their appropriate bucket, setting up rankPosition table.
    for n in range(0, maxSymbolValue1):
        U32 const c = count[n]
        U32 const r = HUF_getIndex(c) + 1
        U32 const pos = rankPosition[r].curr += 1
        assert(pos < maxSymbolValue1)
        huffNode[pos].count = c
        huffNode[pos].byte = n

    # Sort each bucket.
    for n in range(RANK_POSITION_DISTINCT_COUNT_CUTOFF, RANK_POSITION_TABLE_SIZE - 1):
        int const bucketSize = rankPosition[n].curr - rankPosition[n].base
        U32 const bucketStartIdx = rankPosition[n].base
        if bucketSize > 1:
            assert(bucketStartIdx < maxSymbolValue1)
            HUF_simpleQuickSort(huffNode + bucketStartIdx, 0, bucketSize-1)

    assert(HUF_isSorted(huffNode, maxSymbolValue1))


# HUF_buildCTable_wksp() :
# Same as HUF_buildCTable(), but using externally allocated scratch buffer.
# `workSpace` must be aligned on 4-bytes boundaries, and be at least as large as sizeof(HUF_buildCTable_wksp_tables).
STARTNODE = (HUF_SYMBOLVALUE_MAX+1)

# HUF_buildTree():
# Takes the huffNode array sorted by HUF_sort() and builds an unlimited-depth Huffman tree.
#
# @param huffNode        The array sorted by HUF_sort(). Builds the Huffman tree in this array.
# @param maxSymbolValue  The maximum symbol value.
# @return                The smallest node in the Huffman tree (by count).
def HUF_buildTree(huffNode, maxSymbolValue) -> "int":
    nodeElt* const huffNode0 = huffNode - 1
    nonNullRank: "int" = None
    int lowS, lowN
    nodeNb = STARTNODE
    int n, nodeRoot
    DEBUGLOG(5, "HUF_buildTree (alphabet size = %u)", maxSymbolValue + 1)
    # init for parents
    nonNullRank = maxSymbolValue
    while huffNode[nonNullRank].count == 0:
        nonNullRank -= 1
    lowS = nonNullRank
    nodeRoot = nodeNb + lowS - 1
    lowN = nodeNb
    huffNode[nodeNb].count = huffNode[lowS].count + huffNode[lowS-1].count
    huffNode[lowS].parent = huffNode[lowS-1].parent = nodeNb
    nodeNb += 1
    lowS-=2
    for n in range(nodeNb, nodeRoot + 1):
        huffNode[n].count = (1<<30)
    huffNode0[0].count = (1<<31); /* fake entry, strong barrier */

    # create parents
    while nodeNb <= nodeRoot:
        int const n1 = (huffNode[lowS].count < huffNode[lowN].count) ? lowS -= 1 : lowN += 1
        int const n2 = (huffNode[lowS].count < huffNode[lowN].count) ? lowS -= 1 : lowN += 1
        huffNode[nodeNb].count = huffNode[n1].count + huffNode[n2].count
        huffNode[n1].parent = huffNode[n2].parent = nodeNb
        nodeNb += 1

    # distribute weights (unlimited tree height)
    huffNode[nodeRoot].nbBits = 0
    while True:  # was: for(n=nodeRoot-1; n>=STARTNODE; n--)  TODO(snake): figure out what this loop does
        huffNode[n].nbBits = huffNode[ huffNode[n].parent ].nbBits + 1
    for n in range(0, nonNullRank + 1):
        huffNode[n].nbBits = huffNode[ huffNode[n].parent ].nbBits + 1

    DEBUGLOG(6, "Initial distribution of bits completed (%zu sorted symbols)", showHNodeBits(huffNode, maxSymbolValue+1))

    return nonNullRank

#
# HUF_buildCTableFromTree():
# Build the CTable given the Huffman tree in huffNode.
#
# @param[out] CTable         The output Huffman CTable.
# @param      huffNode       The Huffman tree.
# @param      nonNullRank    The last and smallest node in the Huffman tree.
# @param      maxSymbolValue The maximum symbol value.
# @param      maxNbBits      The exact maximum number of bits used in the Huffman tree.
def HUF_buildCTableFromTree(CTable, huffNode, nonNullRank, maxSymbolValue, maxNbBits) -> None:
    HUF_CElt* const ct = CTable + 1
    # fill result into ctable (val, nbBits)
    n: "int" = None
    nbPerRank = [0]
    valPerRank = [0]
    int const alphabetSize = (maxSymbolValue + 1)
    for n in range(0, nonNullRank + 1):
        nbPerRank[huffNode[n].nbBits]++
    # determine starting value per rank
    { U16 min = 0
    while True:  # was: for(n=(int)maxNbBits; n>0; n--)  TODO(snake): figure out what this loop does
        valPerRank[n] = min
        /* get starting value within each rank */
        min += nbPerRank[n]
        min >>= 1
for n in range(0, alphabetSize):
    HUF_setNbBits(ct + huffNode[n].byte, huffNode[n].nbBits); /* push nbBits per symbol, symbol order */
for n in range(0, alphabetSize):
    HUF_setValue(ct + n, valPerRank[HUF_getNbBits(ct[n])]++); /* assign value within rank, symbol order */

def HUF_writeCTableHeader(arg0, maxNbBits, maxSymbolValue): ...

size_t
def HUF_buildCTable_wksp(CTable, count, maxSymbolValue, maxNbBits, workSpace, wkspSize):
    HUF_buildCTable_wksp_tables* const wksp_tables =
    HUF_alignUpWorkspace(workSpace, wkspSize, ZSTD_ALIGNOF(U32))
    nodeElt* const huffNode0 = wksp_tables.huffNodeTbl
    nodeElt* const huffNode = huffNode0+1
    nonNullRank: "int" = None

    HUF_STATIC_ASSERT(HUF_CTABLE_WORKSPACE_SIZE == len(HUF_buildCTable_wksp_tables))

    DEBUGLOG(5, "HUF_buildCTable_wksp (alphabet size = %u)", maxSymbolValue+1)

    # safety checks
    if wkspSize < len(HUF_buildCTable_wksp_tables):
        return ERROR(workSpace_tooSmall)
    if maxNbBits == 0:
        maxNbBits = HUF_TABLELOG_DEFAULT
    if maxSymbolValue > HUF_SYMBOLVALUE_MAX:
        return ERROR(maxSymbolValue_tooLarge)
    ZSTD_memset(huffNode0, 0, len(huffNodeTable))

    # sort, decreasing order
    HUF_sort(huffNode, count, maxSymbolValue, wksp_tables.rankPosition)
    DEBUGLOG(6, "sorted symbols completed (%zu symbols)", showHNodeSymbols(huffNode, maxSymbolValue+1))

    # build tree
    nonNullRank = HUF_buildTree(huffNode, maxSymbolValue)

    # determine and enforce maxTableLog
    maxNbBits = HUF_setMaxHeight(huffNode, nonNullRank, maxNbBits)
    if maxNbBits > HUF_TABLELOG_MAX:
        return ERROR(GENERIC)
        /* check fit into table */

    HUF_buildCTableFromTree(CTable, huffNode, nonNullRank, maxSymbolValue, maxNbBits)

    return maxNbBits

def HUF_estimateCompressedSize(CTable, count, maxSymbolValue) -> "size_t":
    HUF_CElt const* ct = CTable + 1
    nbBits = 0
    s: "int" = None
    for s in range(0, maxSymbolValue + 1):
        nbBits += HUF_getNbBits(ct[s]) * count[s]
    return nbBits >> 3

def HUF_validateCTable(CTable, count, maxSymbolValue) -> "int":
    header = HUF_readCTableHeader(CTable)
    HUF_CElt const* ct = CTable + 1
    bad = 0
    s: "int" = None

    assert(header.tableLog <= HUF_TABLELOG_ABSOLUTEMAX)

    if header.maxSymbolValue < maxSymbolValue:
        return 0

    for s in range(0, maxSymbolValue + 1):
        bad |= (count[s] != 0) & (HUF_getNbBits(ct[s]) == 0)
    return not bad

def HUF_compressBound(size) -> "size_t":
    return HUF_COMPRESSBOUND(size)

# HUF_CStream_t:
# Huffman uses its own BIT_CStream_t implementation.
# There are three major differences from BIT_CStream_t:
# 1. HUF_addBits() takes a HUF_CElt (size_t) which is
# the pair (nbBits, value) in the format:
# format:
# - Bits [0, 4)            = nbBits
# - Bits [4, 64 - nbBits)  = 0
# - Bits [64 - nbBits, 64) = value
# 2. The bitContainer is built from the upper bits and
# right shifted. E.g. to add a new value of N bits
# you right shift the bitContainer by N, then or in
# the new value into the N upper bits.
# 3. The bitstream has two bit containers. You can add
# bits to the second container and merge them into
# the first container.

HUF_BITS_IN_CONTAINER = (len(size_t) * 8)

# typedef struct  (no idea what this block is)
if True:
    bitContainer = [None] * 2  # was size_t[2]
    bitPos = [None] * 2  # was size_t[2]

    startPtr: "BYTE" = None
    ptr: "BYTE" = None
    endPtr: "BYTE" = None

# ! HUF_initCStream():
# Initializes the bitstream.
# @returns 0 or an error code.
def HUF_initCStream(bitC, startPtr, dstCapacity) -> "size_t":
    ZSTD_memset(bitC, 0, len(*bitC))
    bitC.startPtr = startPtr
    bitC.ptr = bitC.startPtr
    bitC.endPtr = bitC.startPtr + dstCapacity - len(bitC.bitContainer[0])
    if dstCapacity <= len(bitC.bitContainer[0]):
        return ERROR(dstSize_tooSmall)
    return 0

# ! HUF_addBits():
# Adds the symbol stored in HUF_CElt elt to the bitstream.
#
# @param elt   The element we're adding. This is a (nbBits, value) pair.
# See the HUF_CStream_t docs for the format.
# @param idx   Insert into the bitstream at this idx.
# @param kFast This is a template parameter. If the bitstream is guaranteed
# to have at least 4 unused bits after this call it may be 1,
# otherwise it must be 0. HUF_addBits() is faster when fast is set.
def HUF_addBits(bitC, elt, idx, kFast) -> "FORCE_INLINE_TEMPLATE void":
    assert(idx <= 1)
    assert(HUF_getNbBits(elt) <= HUF_TABLELOG_ABSOLUTEMAX)
    # This is efficient on x86-64 with BMI2 because shrx
    # only reads the low 6 bits of the register. The compiler
    # knows this and elides the mask. When fast is set,
    # every operation can use the same value loaded from elt.
    bitC.bitContainer[idx] >>= HUF_getNbBits(elt)
    bitC.bitContainer[idx] |= kFast ? HUF_getValueFast(elt) : HUF_getValue(elt)
    # We only read the low 8 bits of bitC->bitPos[idx] so it
    # doesn't matter that the high bits have noise from the value.
    bitC.bitPos[idx] += HUF_getNbBitsFast(elt)
    assert((bitC.bitPos[idx] & 0xFF) <= HUF_BITS_IN_CONTAINER)
    # The last 4-bits of elt are dirty if fast is set,
    # so we must not be overwriting bits that have already been
    # inserted into the bit container.
    # #if DEBUGLEVEL >= 1
    if True:  # scoped block (python does not have those, so here is an if)
        size_t const nbBits = HUF_getNbBits(elt)
        size_t const dirtyBits = nbBits == 0 ? 0 : ZSTD_highbit32(nbBits) + 1
        dirtyBits
        # Middle bits are 0.
        assert(((elt >> dirtyBits) << (dirtyBits + nbBits)) == 0)
        # We didn't overwrite any bits in the bit container.
        assert(not kFast or (bitC.bitPos[idx] & 0xFF) <= HUF_BITS_IN_CONTAINER)
        dirtyBits
    # #endif

def HUF_zeroIndex1(bitC) -> "FORCE_INLINE_TEMPLATE void":
    bitC.bitContainer[1] = 0
    bitC.bitPos[1] = 0

# ! HUF_mergeIndex1() :
# Merges the bit container @ index 1 into the bit container @ index 0
# and zeros the bit container @ index 1.
def HUF_mergeIndex1(bitC) -> "FORCE_INLINE_TEMPLATE void":
    assert((bitC.bitPos[1] & 0xFF) < HUF_BITS_IN_CONTAINER)
    bitC.bitContainer[0] >>= (bitC.bitPos[1] & 0xFF)
    bitC.bitContainer[0] |= bitC.bitContainer[1]
    bitC.bitPos[0] += bitC.bitPos[1]
    assert((bitC.bitPos[0] & 0xFF) <= HUF_BITS_IN_CONTAINER)

# ! HUF_flushBits() :
# Flushes the bits in the bit container @ index 0.
#
# @post bitPos will be < 8.
# @param kFast If kFast is set then we must know a-priori that
# the bit container will not overflow.
def HUF_flushBits(bitC, kFast) -> "FORCE_INLINE_TEMPLATE void":
    # The upper bits of bitPos are noisy, so we must mask by 0xFF.
    size_t const nbBits = bitC.bitPos[0] & 0xFF
    size_t const nbBytes = nbBits >> 3
    # The top nbBits bits of bitContainer are the ones we need.
    size_t const bitContainer = bitC.bitContainer[0] >> (HUF_BITS_IN_CONTAINER - nbBits)
    # Mask bitPos to account for the bytes we consumed.
    bitC.bitPos[0] &= 7
    assert(nbBits > 0)
    assert(nbBits <= len(bitC.bitContainer[0]) * 8)
    assert(bitC.ptr <= bitC.endPtr)
    MEM_writeLEST(bitC.ptr, bitContainer)
    bitC.ptr += nbBytes
    assert(not kFast or bitC.ptr <= bitC.endPtr)
    if not kFast and bitC.ptr > bitC.endPtr:
        bitC.ptr = bitC.endPtr
    # bitContainer doesn't need to be modified because the leftover
    # bits are already the top bitPos bits. And we don't care about
    # noise in the lower values.

# ! HUF_endMark()
# @returns The Huffman stream end mark: A 1-bit value = 1.
def HUF_endMark() -> "HUF_CElt":
    endMark: "HUF_CElt" = None
    HUF_setNbBits(endMark, 1)
    HUF_setValue(endMark, 1)
    return endMark

# ! HUF_closeCStream() :
# @return Size of CStream, in bytes,
# or 0 if it could not fit into dstBuffer
def HUF_closeCStream(bitC) -> "size_t":
    HUF_addBits(bitC, HUF_endMark(), /* idx */ 0, /* kFast */ 0)
    HUF_flushBits(bitC, /* kFast */ 0)
        size_t const nbBits = bitC.bitPos[0] & 0xFF
        if bitC.ptr >= bitC.endPtr:
            return 0
            /* overflow detected */
        return (bitC.ptr - bitC.startPtr) + (nbBits > 0)

void: "FORCE_INLINE_TEMPLATE" = None
def HUF_encodeSymbol(bitCPtr, symbol, CTable, idx, fast):
    HUF_addBits(bitCPtr, CTable[symbol], idx, fast)

void: "FORCE_INLINE_TEMPLATE" = None
def HUF_compress1X_usingCTable_internal_body_loop(bitC, ip, srcSize, ct, kUnroll, kFastFlush, kLastFast):
    # Join to kUnroll
    n = srcSize
    rem = n % kUnroll
    if rem > 0:
        while True:  # was: for(; rem > 0; --rem)  TODO(snake): figure out what this loop does
            HUF_encodeSymbol(bitC, ip[n -= 1], ct, 0, /* fast */ 0)
        HUF_flushBits(bitC, kFastFlush)
    assert(n % kUnroll == 0)

    # Join to 2 * kUnroll
    if n % (2 * kUnroll):
        u: "int" = None
        for u in range(1, kUnroll):
            HUF_encodeSymbol(bitC, ip[n - u], ct, 0, 1)
        HUF_encodeSymbol(bitC, ip[n - kUnroll], ct, 0, kLastFast)
        HUF_flushBits(bitC, kFastFlush)
        n -= kUnroll
    assert(n % (2 * kUnroll) == 0)

    while True:  # was: for(; n>0; n-= 2 * kUnroll)  TODO(snake): figure out what this loop does
        # Encode kUnroll symbols into the bitstream @ index 0.
        u: "int" = None
        for u in range(1, kUnroll):
            HUF_encodeSymbol(bitC, ip[n - u], ct, /* idx */ 0, /* fast */ 1)
        HUF_encodeSymbol(bitC, ip[n - kUnroll], ct, /* idx */ 0, /* fast */ kLastFast)
        HUF_flushBits(bitC, kFastFlush)
        # Encode kUnroll symbols into the bitstream @ index 1.
        # This allows us to start filling the bit container
        # without any data dependencies.
        HUF_zeroIndex1(bitC)
        for u in range(1, kUnroll):
            HUF_encodeSymbol(bitC, ip[n - kUnroll - u], ct, /* idx */ 1, /* fast */ 1)
        HUF_encodeSymbol(bitC, ip[n - kUnroll - kUnroll], ct, /* idx */ 1, /* fast */ kLastFast)
        # Merge bitstream @ index 1 into the bitstream @ index 0
        HUF_mergeIndex1(bitC)
        HUF_flushBits(bitC, kFastFlush)
    assert(n == 0)


#
# Returns a tight upper bound on the output space needed by Huffman
# with 8 bytes buffer to handle over-writes. If the output is at least
# this large we don't need to do bounds checks during Huffman encoding.
def HUF_tightCompressBound(srcSize, tableLog) -> "size_t":
    return ((srcSize * tableLog) >> 3) + 8


size_t: "FORCE_INLINE_TEMPLATE" = None
def HUF_compress1X_usingCTable_internal_body(dst, dstSize, src, srcSize, CTable):
    U32 const tableLog = HUF_readCTableHeader(CTable).tableLog
    HUF_CElt const* ct = CTable + 1
    ip = src
    BYTE* const ostart = dst
    BYTE* const oend = ostart + dstSize
    bitC: "HUF_CStream_t" = None

    # init
    if dstSize < 8:
        return 0
        /* not enough space to compress */
    { BYTE* op = ostart
    size_t const initErr = HUF_initCStream(bitC, op, (oend-op))
    if HUF_isError(initErr):
        return 0
        }

    if dstSize < HUF_tightCompressBound(srcSize, tableLog) or tableLog > 11:
        HUF_compress1X_usingCTable_internal_body_loop(bitC, ip, srcSize, ct, /* kUnroll */ MEM_32bits() ? 2 : 4, /* kFast */ 0, /* kLastFast */ 0)
    else:
        if MEM_32bits():
            match tableLog:
                case 11:
                    HUF_compress1X_usingCTable_internal_body_loop(bitC, ip, srcSize, ct, /* kUnroll */ 2, /* kFastFlush */ 1, /* kLastFast */ 0)
                break
                case 10:
                    ZSTD_FALLTHROUGH
                case 9:
                    ZSTD_FALLTHROUGH
                case 8:
                    HUF_compress1X_usingCTable_internal_body_loop(bitC, ip, srcSize, ct, /* kUnroll */ 2, /* kFastFlush */ 1, /* kLastFast */ 1)
                break
                case 7:
                    ZSTD_FALLTHROUGH
                case _:
                    HUF_compress1X_usingCTable_internal_body_loop(bitC, ip, srcSize, ct, /* kUnroll */ 3, /* kFastFlush */ 1, /* kLastFast */ 1)
                break
        else:
            match tableLog:
                case 11:
                    HUF_compress1X_usingCTable_internal_body_loop(bitC, ip, srcSize, ct, /* kUnroll */ 5, /* kFastFlush */ 1, /* kLastFast */ 0)
                break
                case 10:
                    HUF_compress1X_usingCTable_internal_body_loop(bitC, ip, srcSize, ct, /* kUnroll */ 5, /* kFastFlush */ 1, /* kLastFast */ 1)
                break
                case 9:
                    HUF_compress1X_usingCTable_internal_body_loop(bitC, ip, srcSize, ct, /* kUnroll */ 6, /* kFastFlush */ 1, /* kLastFast */ 0)
                break
                case 8:
                    HUF_compress1X_usingCTable_internal_body_loop(bitC, ip, srcSize, ct, /* kUnroll */ 7, /* kFastFlush */ 1, /* kLastFast */ 0)
                break
                case 7:
                    HUF_compress1X_usingCTable_internal_body_loop(bitC, ip, srcSize, ct, /* kUnroll */ 8, /* kFastFlush */ 1, /* kLastFast */ 0)
                break
                case 6:
                    ZSTD_FALLTHROUGH
                case _:
                    HUF_compress1X_usingCTable_internal_body_loop(bitC, ip, srcSize, ct, /* kUnroll */ 9, /* kFastFlush */ 1, /* kLastFast */ 1)
                break
    assert(bitC.ptr <= bitC.endPtr)

    return HUF_closeCStream(bitC)

# #if DYNAMIC_BMI2

size_t: "BMI2_TARGET_ATTRIBUTE" = None
def HUF_compress1X_usingCTable_internal_bmi2(dst, dstSize, src, srcSize, CTable):
    return HUF_compress1X_usingCTable_internal_body(dst, dstSize, src, srcSize, CTable)

size_t: "static" = None
def HUF_compress1X_usingCTable_internal_default(dst, dstSize, src, srcSize, CTable):
    return HUF_compress1X_usingCTable_internal_body(dst, dstSize, src, srcSize, CTable)

size_t: "static" = None
def HUF_compress1X_usingCTable_internal(dst, dstSize, src, srcSize, CTable, flags):
    if ZSTD_USE_BMI2(flags & HUF_flags_bmi2):
        return HUF_compress1X_usingCTable_internal_bmi2(dst, dstSize, src, srcSize, CTable)
    flags
    return HUF_compress1X_usingCTable_internal_default(dst, dstSize, src, srcSize, CTable)

# #else

size_t: "static" = None
def HUF_compress1X_usingCTable_internal(dst, dstSize, src, srcSize, CTable, flags):
    flags
    return HUF_compress1X_usingCTable_internal_body(dst, dstSize, src, srcSize, CTable)

# #endif

def HUF_compress1X_usingCTable(dst, dstSize, src, srcSize, CTable, flags) -> "size_t":
    return HUF_compress1X_usingCTable_internal(dst, dstSize, src, srcSize, CTable, flags)

size_t: "static" = None
def HUF_compress4X_usingCTable_internal(dst, dstSize, src, srcSize, CTable, flags):
    size_t const segmentSize = (srcSize+3)/4; /* first 3 segments */
    ip = src
    const BYTE* const iend = ip + srcSize
    BYTE* const ostart = dst
    BYTE* const oend = ostart + dstSize
    op = ostart

    if dstSize < 6 + 1 + 1 + 1 + 8:
        return 0
        /* minimum space to compress successfully */
    if srcSize < 12:
        return 0
        /* no saving possible : too small input */
    op += 6
    /* jumpTable */

    assert(op <= oend)
    { CHECK_V_F(cSize, HUF_compress1X_usingCTable_internal(op, (oend-op), ip, segmentSize, CTable, flags) )
    if cSize == 0 or cSize > 65535:
        return 0
    MEM_writeLE16(ostart, cSize)
    op += cSize

ip += segmentSize
assert(op <= oend)
{ CHECK_V_F(cSize, HUF_compress1X_usingCTable_internal(op, (oend-op), ip, segmentSize, CTable, flags) )
if cSize == 0 or cSize > 65535:
    return 0
def MEM_writeLE16(ostart, cSize): ...
op += cSize

ip += segmentSize
assert(op <= oend)
{ CHECK_V_F(cSize, HUF_compress1X_usingCTable_internal(op, (oend-op), ip, segmentSize, CTable, flags) )
if cSize == 0 or cSize > 65535:
    return 0
def MEM_writeLE16(ostart, cSize): ...
op += cSize

ip += segmentSize
assert(op <= oend)
assert(ip <= iend)
{ CHECK_V_F(cSize, HUF_compress1X_usingCTable_internal(op, (oend-op), ip, (iend-ip), CTable, flags) )
if cSize == 0 or cSize > 65535:
    return 0
op += cSize

return (op-ostart)

def HUF_compress4X_usingCTable(dst, dstSize, src, srcSize, CTable, flags) -> "size_t":
    return HUF_compress4X_usingCTable_internal(dst, dstSize, src, srcSize, CTable, flags)

# typedef enum

def HUF_compressCTable_internal(ostart, op, oend, src, srcSize, nbStreams, CTable, flags) -> "size_t":
    size_t const cSize = (nbStreams==HUF_singleStream) ?
    def HUF_compress1X_usingCTable_internal(op, op, src, srcSize, arg4, flags):
        HUF_compress4X_usingCTable_internal(op, (oend - op), src, srcSize, CTable, flags)
    if HUF_isError(cSize):
        return cSize
    if cSize==0:
        return 0
    op += cSize
    # check compressibility
    assert(op >= ostart)
    if (op-ostart) >= srcSize-1:
        return 0
    return (op-ostart)

# typedef struct  (no idea what this block is)
if True:
    count = [None] * HUF_SYMBOLVALUE_MAX + 1  # was unsigned[HUF_SYMBOLVALUE_MAX + 1]
    CTable = [None] * HUF_CTABLE_SIZE_ST(HUF_SYMBOLVALUE_MAX)  # was HUF_CElt[HUF_CTABLE_SIZE_ST(HUF_SYMBOLVALUE_MAX)]
    # union  (no idea what this block is)
    if True:
        buildCTable_wksp: "HUF_buildCTable_wksp_tables" = None
        writeCTable_wksp: "HUF_WriteCTableWksp" = None
        hist_wksp = [None] * HIST_WKSP_SIZE_U32  # was U32[HIST_WKSP_SIZE_U32]

SUSPECT_INCOMPRESSIBLE_SAMPLE_SIZE = 4096
SUSPECT_INCOMPRESSIBLE_SAMPLE_RATIO = 10 /* Must be >= 2 */

def HUF_cardinality(count, maxSymbolValue):
    cardinality = 0
    i: "unsigned" = None

    for i in range(0, maxSymbolValue + 1):
        if count[i] != 0:
            cardinality += 1

    return cardinality

def HUF_minTableLog(symbolCardinality):
    minBitsSymbols = ZSTD_highbit32(symbolCardinality) + 1
    return minBitsSymbols

def HUF_optimalTableLog(maxTableLog, srcSize, maxSymbolValue, workSpace, wkspSize, table, count, flags):
    assert(srcSize > 1); /* Not supported, RLE should be used instead */
    assert(wkspSize >= len(HUF_buildCTable_wksp_tables))

    if not (flags & HUF_flags_optimalDepth):
        # cheap evaluation, based on FSE
        return FSE_optimalTableLog_internal(maxTableLog, srcSize, maxSymbolValue, 1)

    { BYTE* dst = workSpace + len(HUF_WriteCTableWksp)
    dstSize = wkspSize - len(HUF_WriteCTableWksp)
    size_t hSize, newSize
    symbolCardinality = HUF_cardinality(count, maxSymbolValue)
    minTableLog = HUF_minTableLog(symbolCardinality)
    optSize = ((size_t) ~0) - 1
    optLog = maxTableLog, optLogGuess

    DEBUGLOG(6, "HUF_optimalTableLog: probing huf depth (srcSize=%zu)", srcSize)

    # Search until size increases
    for optLogGuess in range(minTableLog, maxTableLog + 1):
        DEBUGLOG(7, "checking for huffLog=%u", optLogGuess)

        { size_t maxBits = HUF_buildCTable_wksp(table, count, maxSymbolValue, optLogGuess, workSpace, wkspSize)
        if ERR_isError(maxBits):
            continue

        if maxBits < optLogGuess and optLogGuess > minTableLog:
            break

        hSize = HUF_writeCTable_wksp(dst, dstSize, table, maxSymbolValue, maxBits, workSpace, wkspSize)

    if ERR_isError(hSize):
        continue

    newSize = HUF_estimateCompressedSize(table, count, maxSymbolValue) + hSize

    if newSize > optSize + 1:
        break

    if newSize < optSize:
        optSize = newSize
        optLog = optLogGuess
assert(optLog <= HUF_TABLELOG_MAX)
return optLog

# HUF_compress_internal() :
# `workSpace_align4` must be aligned on 4-bytes boundaries,
# and occupies the same space as a table of HUF_WORKSPACE_SIZE_U64 unsigned
size_t: "static" = None
def HUF_compress_internal(dst, dstSize, src, srcSize, maxSymbolValue, huffLog, nbStreams, workSpace, wkspSize, oldHufTable, repeat, flags):
    HUF_compress_tables_t* const table = HUF_alignUpWorkspace(workSpace, wkspSize, ZSTD_ALIGNOF(size_t))
    BYTE* const ostart = dst
    BYTE* const oend = ostart + dstSize
    op = ostart

    DEBUGLOG(5, "HUF_compress_internal (srcSize=%zu)", srcSize)
    HUF_STATIC_ASSERT(len(*table) + HUF_WORKSPACE_MAX_ALIGNMENT <= HUF_WORKSPACE_SIZE)

    # checks & inits
    if wkspSize < len(*table):
        return ERROR(workSpace_tooSmall)
    if not srcSize:
        return 0
        /* Uncompressed */
    if not dstSize:
        return 0
        /* cannot fit anything within dst budget */
    if srcSize > HUF_BLOCKSIZE_MAX:
        return ERROR(srcSize_wrong)
        /* current block size limit */
    if huffLog > HUF_TABLELOG_MAX:
        return ERROR(tableLog_tooLarge)
    if maxSymbolValue > HUF_SYMBOLVALUE_MAX:
        return ERROR(maxSymbolValue_tooLarge)
    if not maxSymbolValue:
        maxSymbolValue = HUF_SYMBOLVALUE_MAX
    if not huffLog:
        huffLog = HUF_TABLELOG_DEFAULT

    # Heuristic : If old table is valid, use it for small inputs
    if (flags & HUF_flags_preferRepeat) and repeat and *repeat == HUF_repeat_valid:
        return HUF_compressCTable_internal(ostart, op, oend, src, srcSize, nbStreams, oldHufTable, flags)

    # If uncompressible data is suspected, do a smaller sampling first
    DEBUG_STATIC_ASSERT(SUSPECT_INCOMPRESSIBLE_SAMPLE_RATIO >= 2)
    if (flags & HUF_flags_suspectUncompressible) and srcSize >= (SUSPECT_INCOMPRESSIBLE_SAMPLE_SIZE * SUSPECT_INCOMPRESSIBLE_SAMPLE_RATIO):
        largestTotal = 0
        DEBUGLOG(5, "input suspected incompressible : sampling to check")
        { unsigned maxSymbolValueBegin = maxSymbolValue
        CHECK_V_F(largestBegin, HIST_count_simple (table.count, maxSymbolValueBegin, src, SUSPECT_INCOMPRESSIBLE_SAMPLE_SIZE) )
        largestTotal += largestBegin
    { unsigned maxSymbolValueEnd = maxSymbolValue
    CHECK_V_F(largestEnd, HIST_count_simple (table.count, maxSymbolValueEnd, src + srcSize - SUSPECT_INCOMPRESSIBLE_SAMPLE_SIZE, SUSPECT_INCOMPRESSIBLE_SAMPLE_SIZE) )
    largestTotal += largestEnd
if largestTotal <= ((2 * SUSPECT_INCOMPRESSIBLE_SAMPLE_SIZE) >> 7)+4:
    return 0
    /* heuristic : probably not compressible enough */

# Scan input and build symbol stats
{ CHECK_V_F(largest, HIST_count_wksp (table.count, maxSymbolValue, src, srcSize, table.wksps.hist_wksp, len(table.wksps.hist_wksp)) )
if largest == srcSize:
    *ostart = (src)[0]
    return 1
if largest <= (srcSize >> 7)+4:
    return 0
    /* heuristic : probably not compressible enough */
def DEBUGLOG(symbols, count, maxSymbolValue): ...

# Check validity of previous table
if repeat and *repeat == HUF_repeat_check and not HUF_validateCTable(oldHufTable, table.count, maxSymbolValue):
    *repeat = HUF_repeat_none
# Heuristic : use existing table for small inputs
if (flags & HUF_flags_preferRepeat) and repeat and *repeat != HUF_repeat_none:
    return HUF_compressCTable_internal(ostart, op, oend, src, srcSize, nbStreams, oldHufTable, flags)

# Build Huffman Tree
huffLog = HUF_optimalTableLog(huffLog, srcSize, maxSymbolValue, table.wksps, len(table.wksps), table.CTable, table.count, flags)
{ size_t const maxBits = HUF_buildCTable_wksp(table.CTable, table.count, maxSymbolValue, huffLog, table.wksps.buildCTable_wksp, len(table.wksps.buildCTable_wksp))
def CHECK_F(maxBits): ...
huffLog = maxBits
def DEBUGLOG(symbols, CTable, maxSymbolValue): ...

# Write table description header
{ CHECK_V_F(hSize, HUF_writeCTable_wksp(op, dstSize, table.CTable, maxSymbolValue, huffLog, table.wksps.writeCTable_wksp, len(table.wksps.writeCTable_wksp)) )
# Check if using previous huffman table is beneficial
if repeat and *repeat != HUF_repeat_none:
    size_t const oldSize = HUF_estimateCompressedSize(oldHufTable, table.count, maxSymbolValue)
    size_t const newSize = HUF_estimateCompressedSize(table.CTable, table.count, maxSymbolValue)
    if oldSize <= hSize + newSize or hSize + 12 >= srcSize:
        return HUF_compressCTable_internal(ostart, op, oend, src, srcSize, nbStreams, oldHufTable, flags)

# Use the new huffman table
if hSize + 12 >= srcSize:
    return 0
op += hSize
if repeat:
    *repeat = HUF_repeat_none
if oldHufTable:
    ZSTD_memcpy(oldHufTable, table.CTable, len(table.CTable)); /* Save table */
return HUF_compressCTable_internal(ostart, op, oend, src, srcSize, nbStreams, table.CTable, flags)

def HUF_compress1X_repeat(dst, dstSize, src, srcSize, maxSymbolValue, huffLog, workSpace, wkspSize, hufTable, repeat, flags) -> "size_t":
    DEBUGLOG(5, "HUF_compress1X_repeat (srcSize = %zu)", srcSize)
    return HUF_compress_internal(dst, dstSize, src, srcSize, maxSymbolValue, huffLog, HUF_singleStream, workSpace, wkspSize, hufTable, repeat, flags)

# HUF_compress4X_repeat():
# compress input using 4 streams.
# consider skipping quickly
# reuse an existing huffman compression table
def HUF_compress4X_repeat(dst, dstSize, src, srcSize, maxSymbolValue, huffLog, workSpace, wkspSize, hufTable, repeat, flags) -> "size_t":
    DEBUGLOG(5, "HUF_compress4X_repeat (srcSize = %zu)", srcSize)
    return HUF_compress_internal(dst, dstSize, src, srcSize, maxSymbolValue, huffLog, HUF_fourStreams, workSpace, wkspSize, hufTable, repeat, flags)
