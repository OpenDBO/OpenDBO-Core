# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstd_opt.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstd_opt.c` (1579 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
The GIL will protect us.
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

from zstd_compress_internal import *  # noqa: F403 (it is fine)
from hist import *  # noqa: F403 (it is fine)
from zstd_opt import *  # noqa: F403 (it is fine)

# #if !defined(ZSTD_EXCLUDE_BTLAZY2_BLOCK_COMPRESSOR) \  (preprocessor? i barely know her)
or not defined(ZSTD_EXCLUDE_BTOPT_BLOCK_COMPRESSOR) \
or not defined(ZSTD_EXCLUDE_BTULTRA_BLOCK_COMPRESSOR)

ZSTD_LITFREQ_ADD = 2 /* scaling factor for litFreq, so that frequencies adapt faster to stats */
ZSTD_MAX_PRICE = (1<<30)

ZSTD_PREDEF_THRESHOLD = 8 /* if srcSize < ZSTD_PREDEF_THRESHOLD, symbols' cost is assumed static, directly determined by pre-defined distributions */


# -
# Price functions for optimal parser

# #if 0    /* approximation at bit level (for tests) */
BITCOST_ACCURACY = 0
BITCOST_MULTIPLIER = (1 << BITCOST_ACCURACY)
WEIGHT = lambda stat, opt: ((opt), ZSTD_bitWeight(stat))
# #elif 0  /* fractional bit accuracy (for tests) */
BITCOST_ACCURACY = 8
BITCOST_MULTIPLIER = (1 << BITCOST_ACCURACY)
WEIGHT = lambda stat,opt: ((opt), ZSTD_fracWeight(stat))
# #else    /* opt==approx, ultra==accurate */
BITCOST_ACCURACY = 8
BITCOST_MULTIPLIER = (1 << BITCOST_ACCURACY)
WEIGHT = lambda stat,opt: ((opt) ? ZSTD_fracWeight(stat) : ZSTD_bitWeight(stat))
# #endif

# ZSTD_bitWeight() :
# provide estimated "cost" of a stat in full bits only
def ZSTD_bitWeight(stat) -> "MEM_STATIC U32":
    return (ZSTD_highbit32(stat+1) * BITCOST_MULTIPLIER)

# ZSTD_fracWeight() :
# provide fractional-bit "cost" of a stat,
# using linear interpolation approximation
def ZSTD_fracWeight(rawStat) -> "MEM_STATIC U32":
    U32 const stat = rawStat + 1
    U32 const hb = ZSTD_highbit32(stat)
    U32 const BWeight = hb * BITCOST_MULTIPLIER
    # Fweight was meant for "Fractional weight"
    # but it's effectively a value between 1 and 2
    # using fixed point arithmetic
    U32 const FWeight = (stat << BITCOST_ACCURACY) >> hb
    U32 const weight = BWeight + FWeight
    assert(hb + BITCOST_ACCURACY < 31)
    return weight

# #if (DEBUGLEVEL>=2)
# debugging function,
# @return price in bytes as fractional value
# for debug messages only
def ZSTD_fCost(price) -> "MEM_STATIC double":
    return price / (BITCOST_MULTIPLIER*8)
# #endif

def ZSTD_compressedLiterals(optPtr) -> "int":
    return optPtr.literalCompressionMode != ZSTD_ps_disable

def ZSTD_setBasePrices(optPtr, optLevel) -> None:
    if ZSTD_compressedLiterals(optPtr):
        optPtr.litSumBasePrice = WEIGHT(optPtr.litSum, optLevel)
    optPtr.litLengthSumBasePrice = WEIGHT(optPtr.litLengthSum, optLevel)
    optPtr.matchLengthSumBasePrice = WEIGHT(optPtr.matchLengthSum, optLevel)
    optPtr.offCodeSumBasePrice = WEIGHT(optPtr.offCodeSum, optLevel)


def sum_u32(table, nbElts) -> "U32":
    n: "size_t" = None
    total = 0
    for n in range(0, nbElts):
        total += table[n]
    return total

# typedef enum

U32: "static" = None
def ZSTD_downscaleStats(table, lastEltIndex, shift, base1):
    U32 s, sum=0
    DEBUGLOG(5, "ZSTD_downscaleStats (nbElts=%u, shift=%u)", lastEltIndex+1, shift )
    assert(shift < 30)
    for s in range(0, lastEltIndex+1):
        base = base1 ? 1 : (table[s]>0)
        newStat = base + (table[s] >> shift)
        sum += newStat
        table[s] = newStat
    return sum

# ZSTD_scaleStats() :
# reduce all elt frequencies in table if sum too large
# return the resulting sum of elements
def ZSTD_scaleStats(table, lastEltIndex, logTarget) -> "U32":
    U32 const prevsum = sum_u32(table, lastEltIndex+1)
    U32 const factor = prevsum >> logTarget
    DEBUGLOG(5, "ZSTD_scaleStats (nbElts=%u, target=%u)", lastEltIndex+1, logTarget)
    assert(logTarget < 30)
    if factor <= 1:
        return prevsum
    return ZSTD_downscaleStats(table, lastEltIndex, ZSTD_highbit32(factor), base_1guaranteed)

# Dictionary tables can assign costs at or above the frequency scale:
# absent FSE symbols cost tableLog+1, and the Huffman reader accepts tables
# deeper than LitHufLog. Keep a minimum frequency of 1 without underflowing
# the shift. A zero cost also retains its historical minimum frequency.
def ZSTD_freqFromBitCost(bitCost, scaleLog) -> "U32":
    assert(scaleLog < 31)
    return bitCost > 0 and bitCost < scaleLog ? 1 << (scaleLog - bitCost) : 1

# ZSTD_rescaleFreqs() :
# if first block (detected by optPtr->litLengthSum == 0) : init statistics
# take hints from dictionary if there is one
# and init from zero if there is none,
# using src for literals stats, and baseline stats for sequence symbols
# otherwise downscale existing stats, to be used as seed for next block.
void: "static" = None
def ZSTD_rescaleFreqs(optPtr, src, srcSize, optLevel):
    int const compressedLiterals = ZSTD_compressedLiterals(optPtr)
    DEBUGLOG(5, "ZSTD_rescaleFreqs (srcSize=%u)", srcSize)
    optPtr.priceType = zop_dynamic

    if optPtr.litLengthSum == 0:
        { /* no literals stats collected . first block assumed . init */

    # heuristic: use pre-defined stats for too small inputs
    if srcSize <= ZSTD_PREDEF_THRESHOLD:
        DEBUGLOG(5, "srcSize <= %i : use predefined stats", ZSTD_PREDEF_THRESHOLD)
        optPtr.priceType = zop_predef

    assert(optPtr.symbolCosts != None)
    if optPtr.symbolCosts.huf.repeatMode == HUF_repeat_valid:

        # huffman stats covering the full value set : table presumed generated by dictionary
        optPtr.priceType = zop_dynamic

        if compressedLiterals:
            # generate literals statistics from huffman table
            lit: "unsigned" = None
            assert(optPtr.litFreq != None)
            optPtr.litSum = 0
            for lit in range(0, MaxLit + 1):
                U32 const scaleLog = 11
                /* scale to 2K */
                U32 const bitCost = HUF_getNbBitsFromCTable(optPtr.symbolCosts.huf.CTable, lit)
                optPtr.litFreq[lit] = ZSTD_freqFromBitCost(bitCost, scaleLog)
                optPtr.litSum += optPtr.litFreq[lit]

        { unsigned ll
        llstate: "FSE_CState_t" = None
        FSE_initCState(llstate, optPtr.symbolCosts.fse.litlengthCTable)
        optPtr.litLengthSum = 0
        for ll in range(0, MaxLL + 1):
            U32 const scaleLog = 10
            /* scale to 1K */
            U32 const bitCost = FSE_getMaxNbBits(llstate.symbolTT, ll)
            optPtr.litLengthFreq[ll] = ZSTD_freqFromBitCost(bitCost, scaleLog)
            optPtr.litLengthSum += optPtr.litLengthFreq[ll]

    { unsigned ml
    mlstate: "FSE_CState_t" = None
    FSE_initCState(mlstate, optPtr.symbolCosts.fse.matchlengthCTable)
    optPtr.matchLengthSum = 0
    for ml in range(0, MaxML + 1):
        U32 const scaleLog = 10
        U32 const bitCost = FSE_getMaxNbBits(mlstate.symbolTT, ml)
        optPtr.matchLengthFreq[ml] = ZSTD_freqFromBitCost(bitCost, scaleLog)
        optPtr.matchLengthSum += optPtr.matchLengthFreq[ml]

{ unsigned of
ofstate: "FSE_CState_t" = None
def FSE_initCState(ofstate, offcodeCTable): ...
optPtr.offCodeSum = 0
for of in range(0, MaxOff + 1):
    U32 const scaleLog = 10
    U32 const bitCost = FSE_getMaxNbBits(ofstate.symbolTT, of)
    optPtr.offCodeFreq[of] = ZSTD_freqFromBitCost(bitCost, scaleLog)
    optPtr.offCodeSum += optPtr.offCodeFreq[of]

else:
    { /* first block, no dictionary */

assert(optPtr.litFreq != None)
if compressedLiterals:
    # base initial cost of literals on direct frequency within src
    lit = MaxLit
    HIST_count_simple(optPtr.litFreq, lit, src, srcSize); /* use raw first block to init statistics */
    optPtr.litSum = ZSTD_downscaleStats(optPtr.litFreq, MaxLit, 8, base_0possible)

{ unsigned const baseLLfreqs[MaxLL+1] = [  # initializer list, now a list
    4, 2, 1, 1, 1, 1, 1, 1,
    1, 1, 1, 1, 1, 1, 1, 1,
    1, 1, 1, 1, 1, 1, 1, 1,
    1, 1, 1, 1, 1, 1, 1, 1,
    1, 1, 1, 1,
    ]
def ZSTD_memcpy(baseLLfreqs): ...
optPtr.litLengthSum = sum_u32(baseLLfreqs, MaxLL+1)

{ unsigned ml
for ml in range(0, MaxML + 1):
    optPtr.matchLengthFreq[ml] = 1
optPtr.matchLengthSum = MaxML+1

{ unsigned const baseOFCfreqs[MaxOff+1] = [  # initializer list, now a list
    6, 2, 1, 1, 2, 3, 4, 4,
    4, 3, 2, 1, 1, 1, 1, 1,
    1, 1, 1, 1, 1, 1, 1, 1,
    1, 1, 1, 1, 1, 1, 1, 1,
    ]
def ZSTD_memcpy(baseOFCfreqs): ...
optPtr.offCodeSum = sum_u32(baseOFCfreqs, MaxOff+1)


else:
    { /* block : scale down accumulated statistics */

if compressedLiterals:
    optPtr.litSum = ZSTD_scaleStats(optPtr.litFreq, MaxLit, 12)
optPtr.litLengthSum = ZSTD_scaleStats(optPtr.litLengthFreq, MaxLL, 11)
optPtr.matchLengthSum = ZSTD_scaleStats(optPtr.matchLengthFreq, MaxML, 11)
optPtr.offCodeSum = ZSTD_scaleStats(optPtr.offCodeFreq, MaxOff, 11)

def ZSTD_setBasePrices(optPtr, optLevel): ...

# ZSTD_rawLiteralsCost() :
# price of literals (only) in specified segment (which length can be 0).
# does not include price of literalLength symbol
def ZSTD_rawLiteralsCost(literals, litLength, optPtr, optLevel) -> "U32":
    DEBUGLOG(8, "ZSTD_rawLiteralsCost (%u literals)", litLength)
    if litLength == 0:
        return 0

    if not ZSTD_compressedLiterals(optPtr):
        return (litLength << 3) * BITCOST_MULTIPLIER; /* Uncompressed - 8 bytes per literal. */

    if optPtr.priceType == zop_predef:
        return (litLength*6) * BITCOST_MULTIPLIER; /* 6 bit per literal - no statistic used */

    # dynamic statistics
    { U32 price = optPtr.litSumBasePrice * litLength
    U32 const litPriceMax = optPtr.litSumBasePrice - BITCOST_MULTIPLIER
    u: "U32" = None
    assert(optPtr.litSumBasePrice >= BITCOST_MULTIPLIER)
    for u in range(0, litLength):
        litPrice = WEIGHT(optPtr.litFreq[literals[u]], optLevel)
        if UNLIKELY(litPrice > litPriceMax):
            litPrice = litPriceMax
        price -= litPrice
    return price

# ZSTD_litLengthPrice() :
# cost of literalLength symbol
def ZSTD_litLengthPrice(litLength, optPtr, optLevel) -> "U32":
    assert(litLength <= ZSTD_BLOCKSIZE_MAX)
    if optPtr.priceType == zop_predef:
        return WEIGHT(litLength, optLevel)

    # ZSTD_LLcode() can't compute litLength price for sizes >= ZSTD_BLOCKSIZE_MAX
    # because it isn't representable in the zstd format.
    # So instead just pretend it would cost 1 bit more than ZSTD_BLOCKSIZE_MAX - 1.
    # In such a case, the block would be all literals.
    if litLength == ZSTD_BLOCKSIZE_MAX:
        return BITCOST_MULTIPLIER + ZSTD_litLengthPrice(ZSTD_BLOCKSIZE_MAX - 1, optPtr, optLevel)

    # dynamic statistics
    { U32 const llCode = ZSTD_LLcode(litLength)
    return (LL_bits[llCode] * BITCOST_MULTIPLIER)
    + optPtr.litLengthSumBasePrice
    - WEIGHT(optPtr.litLengthFreq[llCode], optLevel)

# ZSTD_getMatchPrice() :
# Provides the cost of the match part (offset + matchLength) of a sequence.
# Must be combined with ZSTD_fullLiteralsCost() to get the full cost of a sequence.
# @offBase : sumtype, representing an offset or a repcode, and using numeric representation of ZSTD_storeSeq()
# @optLevel: when <2, favors small offset for decompression speed (improved cache efficiency)
U32: "FORCE_INLINE_TEMPLATE" = None
def ZSTD_getMatchPrice(offBase, matchLength, optPtr, optLevel):
    price: "U32" = None
    U32 const offCode = ZSTD_highbit32(offBase)
    U32 const mlBase = matchLength - MINMATCH
    assert(matchLength >= MINMATCH)

    if optPtr.priceType == zop_predef:
        /* fixed scheme, does not use statistics */
    return WEIGHT(mlBase, optLevel)
    + ((16 + offCode) * BITCOST_MULTIPLIER); /* emulated offset cost */

    # dynamic statistics
    price = (offCode * BITCOST_MULTIPLIER) + (optPtr.offCodeSumBasePrice - WEIGHT(optPtr.offCodeFreq[offCode], optLevel))
    if (optLevel<2) /*static*/ and offCode >= 20:
        price += (offCode-19)*2 * BITCOST_MULTIPLIER; /* handicap for long distance offsets, favor decompression speed */

    # match Length
    { U32 const mlCode = ZSTD_MLcode(mlBase)
    price += (ML_bits[mlCode] * BITCOST_MULTIPLIER) + (optPtr.matchLengthSumBasePrice - WEIGHT(optPtr.matchLengthFreq[mlCode], optLevel))

price += BITCOST_MULTIPLIER / 5
/* heuristic : make matches a bit more costly to favor less sequences . faster decompression speed */

def DEBUGLOG(u=%u", matchLength, price): ...
return price

# ZSTD_updateStats() :
# assumption : literals + litLength <= iend
def ZSTD_updateStats(optPtr, litLength, literals, offBase, matchLength) -> None:
    # literals
    if ZSTD_compressedLiterals(optPtr):
        u: "U32" = None
        for u in range(0, litLength):
            optPtr.litFreq[literals[u]] += ZSTD_LITFREQ_ADD
        optPtr.litSum += litLength*ZSTD_LITFREQ_ADD

    # literal Length
    { U32 const llCode = ZSTD_LLcode(litLength)
    optPtr.litLengthFreq[llCode]++
    optPtr.litLengthSum += 1

# offset code : follows storeSeq() numeric representation
{ U32 const offCode = ZSTD_highbit32(offBase)
assert(offCode <= MaxOff)
optPtr.offCodeFreq[offCode]++
optPtr.offCodeSum += 1

# match Length
{ U32 const mlBase = matchLength - MINMATCH
U32 const mlCode = ZSTD_MLcode(mlBase)
optPtr.matchLengthFreq[mlCode]++
optPtr.matchLengthSum += 1


# ZSTD_readMINMATCH() :
# function safe only for comparisons
# assumption : memPtr must be at least 4 bytes before end of buffer
def ZSTD_readMINMATCH(memPtr, length) -> "MEM_STATIC U32":
    match length:
        case _:
            case 4:
                return MEM_read32(memPtr)
        case 3:
            if (MEM_isLittleEndian())
        return MEM_read32(memPtr)<<8
        else:
            return MEM_read32(memPtr)>>8


# Update hashTable3 up to ip (excluded)
# Assumption : always within prefix (i.e. not within extDict)
static
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_insertAndFindFirstIndexHash3(ms, nextToUpdate3, ip) -> "U32":
    U32* const hashTable3 = ms.hashTable3
    U32 const hashLog3 = ms.hashLog3
    const BYTE* const base = ms.window.base
    idx = *nextToUpdate3
    U32 const target = (ip - base)
    size_t const hash3 = ZSTD_hash3Ptr(ip, hashLog3)
    assert(hashLog3 > 0)

    while idx < target:
        hashTable3[ZSTD_hash3Ptr(base+idx, hashLog3)] = idx
        idx += 1

    *nextToUpdate3 = target
    return hashTable3[hash3]


# -
# Binary Tree search
# ZSTD_insertBt1() : add one or multiple positions to tree.
# @param ip assumed <= iend-8 .
# @param target The target of ZSTD_updateTree_internal() - we are filling to this position
# @return : nb of positions added
static
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_insertBt1(ms, ip, iend, target, mls, extDict) -> "U32":
    const ZSTD_compressionParameters* const cParams = ms.cParams
    U32* const hashTable = ms.hashTable
    U32 const hashLog = cParams.hashLog
    size_t const h = ZSTD_hashPtr(ip, hashLog, mls)
    U32* const bt = ms.chainTable
    U32 const btLog = cParams.chainLog - 1
    U32 const btMask = (1 << btLog) - 1
    matchIndex = hashTable[h]
    commonLengthSmaller = 0, commonLengthLarger=0
    const BYTE* const base = ms.window.base
    const BYTE* const dictBase = ms.window.dictBase
    dictLimit = ms.window.dictLimit
    const BYTE* const dictEnd = dictBase + dictLimit
    const BYTE* const prefixStart = base + dictLimit
    match: "BYTE" = None
    curr = (ip-base)
    btLow = btMask >= curr ? 0 : curr - btMask
    smallerPtr = bt + 2*(curr&btMask)
    largerPtr = smallerPtr + 1
    dummy32: "U32" = None
    /* to be nullified at the end */
    # windowLow is based on target because
    # we only need positions that will be in the window at the end of the tree update.
    U32 const windowLow = ZSTD_getLowestMatchIndex(ms, target, cParams.windowLog)
    matchEndIdx = curr+8+1
    bestLength = 8
    nbCompares = 1 << cParams.searchLog
    # #ifdef ZSTD_C_PREDICT
    predictedSmall = *(bt + 2*((curr-1)&btMask) + 0)
    predictedLarge = *(bt + 2*((curr-1)&btMask) + 1)
    predictedSmall += (predictedSmall>0)
    predictedLarge += (predictedLarge>0)
    # #endif /* ZSTD_C_PREDICT */

    DEBUGLOG(8, "ZSTD_insertBt1 (%u)", curr)

    assert(curr <= target)
    assert(ip <= iend-8); /* required for h calculation */
    hashTable[h] = curr
    /* Update Hash Table */

    assert(windowLow > 0)
    while True:  # was: for(; nbCompares && (matchIndex >= windowLow); --nbCompares)  TODO(snake): figure out what this loop does
        U32* const nextPtr = bt + 2*(matchIndex & btMask)
        matchLength = MIN(commonLengthSmaller, commonLengthLarger); /* guaranteed minimum nb of common bytes */
        assert(matchIndex < curr)

        # #ifdef ZSTD_C_PREDICT   /* note : can create issues when hlog small <= 11 */
        predictPtr = bt + 2*((matchIndex-1) & btMask); /* written self way, as bt is a roll buffer */
        if matchIndex == predictedSmall:
            # no need to check length, result known
            *smallerPtr = matchIndex
            if matchIndex <= btLow:
                smallerPtr=dummy32
                break
            smallerPtr = nextPtr+1
            /* "smaller" => larger of match */
            matchIndex = nextPtr[1]; /* matchIndex larger than previous (closer to current) */
            predictedSmall = predictPtr[1] + (predictPtr[1]>0)
            continue
        if matchIndex == predictedLarge:
            *largerPtr = matchIndex
            if matchIndex <= btLow:
                largerPtr=dummy32
                break
            largerPtr = nextPtr
            matchIndex = nextPtr[0]
            predictedLarge = predictPtr[0] + (predictPtr[0]>0)
            continue
        # #endif

        if not extDict or (matchIndex+matchLength >= dictLimit):
            assert(matchIndex+matchLength >= dictLimit); /* might be wrong if actually extDict */
            match = base + matchIndex
            matchLength += ZSTD_count(ip+matchLength, match+matchLength, iend)
        else:
            match = dictBase + matchIndex
            matchLength += ZSTD_count_2segments(ip+matchLength, match+matchLength, iend, dictEnd, prefixStart)
            if matchIndex+matchLength >= dictLimit:
                match = base + matchIndex
                /* to prepare for next usage of match[matchLength] */

        if matchLength > bestLength:
            bestLength = matchLength
            if matchLength > matchEndIdx - matchIndex:
                matchEndIdx = matchIndex + matchLength

        if ip+matchLength == iend:
            { /* equal : no way to know if inf or sup */
        break
        /* drop , to guarantee consistency
        miss a bit of compression, but other solutions can corrupt tree */

    if match[matchLength] < ip[matchLength]:
        { /* necessarily within buffer */
    # match is smaller than current
    *smallerPtr = matchIndex
    /* update smaller idx */
    commonLengthSmaller = matchLength
    /* all smaller will now have at least self guaranteed common length */
    if matchIndex <= btLow:
        smallerPtr=dummy32
        break
    smallerPtr = nextPtr+1
    /* "candidate" => larger than match, which was smaller than target */
    matchIndex = nextPtr[1]
    /* matchIndex, larger than previous and closer to current */
else:
    # match is larger than current
    *largerPtr = matchIndex
    commonLengthLarger = matchLength
    if matchIndex <= btLow:
        largerPtr=dummy32
        break
    largerPtr = nextPtr
    matchIndex = nextPtr[0]

*smallerPtr = *largerPtr = 0
{ U32 positions = 0
if bestLength > 384:
    positions = MIN(192, (bestLength - 384))
    /* speed optimization */
assert(matchEndIdx > curr + 8)
return MAX(positions, matchEndIdx - (curr + 8))

FORCE_INLINE_TEMPLATE
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_updateTree_internal(ms, ip, iend, mls, dictMode) -> None:
    const BYTE* const base = ms.window.base
    U32 const target = (ip - base)
    idx = ms.nextToUpdate
    DEBUGLOG(7, "ZSTD_updateTree_internal, from %u to %u  (dictMode:%u)", idx, target, dictMode)

    while idx < target:
        U32 const forward = ZSTD_insertBt1(ms, base+idx, iend, target, mls, dictMode == ZSTD_extDict)
        assert(idx < (idx + forward))
        idx += forward
    assert((ip - base) <= (-1))
    assert((iend - base) <= (-1))
    ms.nextToUpdate = target

def ZSTD_updateTree(ms, ip, iend) -> None:
    ZSTD_updateTree_internal(ms, ip, iend, ms.cParams.minMatch, ZSTD_noDict)

FORCE_INLINE_TEMPLATE
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
U32
def ZSTD_insertBtAndGetAllMatches(matches, ms, nextToUpdate3, ip, iLimit, dictMode, rep, ll0, lengthToBeat, template):
    const ZSTD_compressionParameters* const cParams = ms.cParams
    U32 const sufficient_len = MIN(cParams.targetLength, ZSTD_OPT_NUM -1)
    const BYTE* const base = ms.window.base
    U32 const curr = (ip-base)
    U32 const hashLog = cParams.hashLog
    U32 const minMatch = (mls==3) ? 3 : 4
    U32* const hashTable = ms.hashTable
    size_t const h = ZSTD_hashPtr(ip, hashLog, mls)
    matchIndex = hashTable[h]
    U32* const bt = ms.chainTable
    U32 const btLog = cParams.chainLog - 1
    U32 const btMask= (1 << btLog) - 1
    commonLengthSmaller = 0, commonLengthLarger=0
    const BYTE* const dictBase = ms.window.dictBase
    U32 const dictLimit = ms.window.dictLimit
    const BYTE* const dictEnd = dictBase + dictLimit
    const BYTE* const prefixStart = base + dictLimit
    U32 const btLow = (btMask >= curr) ? 0 : curr - btMask
    U32 const windowLow = ZSTD_getLowestMatchIndex(ms, curr, cParams.windowLog)
    U32 const matchLow = windowLow ? windowLow : 1
    smallerPtr = bt + 2*(curr&btMask)
    largerPtr = bt + 2*(curr&btMask) + 1
    matchEndIdx = curr+8+1
    /* farthest referenced position of any match => detects repetitive patterns */
    dummy32: "U32" = None
    /* to be nullified at the end */
    mnum = 0
    nbCompares = 1 << cParams.searchLog

    dms = dictMode == ZSTD_dictMatchState ? ms.dictMatchState : None
    const ZSTD_compressionParameters* const dmsCParams =
    dictMode == ZSTD_dictMatchState ? dms.cParams : None
    const BYTE* const dmsBase = dictMode == ZSTD_dictMatchState ? dms.window.base : None
    const BYTE* const dmsEnd = dictMode == ZSTD_dictMatchState ? dms.window.nextSrc : None
    U32 const dmsHighLimit = dictMode == ZSTD_dictMatchState ? (dmsEnd - dmsBase) : 0
    U32 const dmsLowLimit = dictMode == ZSTD_dictMatchState ? dms.window.lowLimit : 0
    U32 const dmsIndexDelta = dictMode == ZSTD_dictMatchState ? windowLow - dmsHighLimit : 0
    U32 const dmsHashLog = dictMode == ZSTD_dictMatchState ? dmsCParams.hashLog : hashLog
    U32 const dmsBtLog = dictMode == ZSTD_dictMatchState ? dmsCParams.chainLog - 1 : btLog
    U32 const dmsBtMask = dictMode == ZSTD_dictMatchState ? (1 << dmsBtLog) - 1 : 0
    U32 const dmsBtLow = dictMode == ZSTD_dictMatchState and dmsBtMask < dmsHighLimit - dmsLowLimit ? dmsHighLimit - dmsBtMask : dmsLowLimit

    bestLength = lengthToBeat-1
    DEBUGLOG(8, "ZSTD_insertBtAndGetAllMatches: current=%u", curr)

    # check repCode
    assert(ll0 <= 1); /* necessarily 1 or 0 */
    { U32 const lastR = ZSTD_REP_NUM + ll0
    repCode: "U32" = None
    for repCode in range(ll0, lastR):
        U32 const repOffset = (repCode==ZSTD_REP_NUM) ? (rep[0] - 1) : rep[repCode]
        U32 const repIndex = curr - repOffset
        repLen = 0
        assert(curr >= dictLimit)
        if repOffset-1 /* intentional overflow, discards 0 and -1 */ < curr-dictLimit:
            { /* equivalent to `curr > repIndex >= dictLimit` */
        # We must validate the repcode offset because when we're using a dictionary the
        # valid offset range shrinks when the dictionary goes out of bounds.
        if (repIndex >= windowLow) & (ZSTD_readMINMATCH(ip, minMatch) == ZSTD_readMINMATCH(ip - repOffset, minMatch)):
            repLen = ZSTD_count(ip+minMatch, ip+minMatch-repOffset, iLimit) + minMatch
    else:
        { /* repIndex < dictLimit or repIndex >= curr */
    const BYTE* const repMatch = dictMode == ZSTD_dictMatchState ?
    dmsBase + repIndex - dmsIndexDelta :
        pass  # TODO(snake): port the rest of this
    dictBase + repIndex
    assert(curr >= windowLow)
    if dictMode == ZSTD_extDict and ( ((repOffset-1) /*intentional overflow*/ < curr - windowLow) /* equivalent to `curr > repIndex >= windowLow` */ & (ZSTD_index_overlap_check(dictLimit, repIndex)) ) and (ZSTD_readMINMATCH(ip, minMatch) == ZSTD_readMINMATCH(repMatch, minMatch)):
        repLen = ZSTD_count_2segments(ip+minMatch, repMatch+minMatch, iLimit, dictEnd, prefixStart) + minMatch
    if dictMode == ZSTD_dictMatchState and ( ((repOffset-1) /*intentional overflow*/ < curr - (dmsLowLimit + dmsIndexDelta)) /* equivalent to `curr > repIndex >= dmsLowLimit` */ & (ZSTD_index_overlap_check(dictLimit, repIndex)) ) and (ZSTD_readMINMATCH(ip, minMatch) == ZSTD_readMINMATCH(repMatch, minMatch)):
        repLen = ZSTD_count_2segments(ip+minMatch, repMatch+minMatch, iLimit, dmsEnd, prefixStart) + minMatch
# save longer solution
if repLen > bestLength:
    DEBUGLOG(8, "found repCode %u (ll0:%u, offset:%u) of length %u", repCode, ll0, repOffset, repLen)
    bestLength = repLen
    matches[mnum].off = REPCODE_TO_OFFBASE(repCode - ll0 + 1); /* expect value between 1 and 3 */
    matches[mnum].len = repLen
    mnum += 1
    if (repLen > sufficient_len) | (ip+repLen == iLimit):
        { /* best possible */
    return mnum

# HC3 match finder
if (mls == 3) /*static*/ and (bestLength < mls):
    U32 const matchIndex3 = ZSTD_insertAndFindFirstIndexHash3(ms, nextToUpdate3, ip)
    if (matchIndex3 >= matchLow) & (curr - matchIndex3 < (1<<18)) /*heuristic : longer distance likely too expensive*/:
        mlen: "size_t" = None
        if (dictMode == ZSTD_noDict) /*static*/ or (dictMode == ZSTD_dictMatchState) /*static*/ or (matchIndex3 >= dictLimit):
            const BYTE* const match = base + matchIndex3
            mlen = ZSTD_count(ip, match, iLimit)
        else:
            const BYTE* const match = dictBase + matchIndex3
            mlen = ZSTD_count_2segments(ip, match, iLimit, dictEnd, prefixStart)

        # save best solution
        if mlen >= mls /* == 3 > bestLength */:
            DEBUGLOG(8, "found small match with hlog3, of length %u", mlen)
            bestLength = mlen
            assert(curr > matchIndex3)
            assert(mnum==0); /* no prior solution */
            matches[0].off = OFFSET_TO_OFFBASE(curr - matchIndex3)
            matches[0].len = mlen
            mnum = 1
            if (mlen > sufficient_len) | (ip+mlen == iLimit):
                { /* best possible length */
            ms.nextToUpdate = curr+1
            /* skip insertion */
            return 1
# no dictMatchState lookup: dicts don't have a populated HC3 table
/* if (mls == 3) */

hashTable[h] = curr
/* Update Hash Table */

while True:  # was: for(; nbCompares && (matchIndex >= matchLow); --nbCompares)  TODO(snake): figure out what this loop does
    U32* const nextPtr = bt + 2*(matchIndex & btMask)
    match: "BYTE" = None
    matchLength = MIN(commonLengthSmaller, commonLengthLarger); /* guaranteed minimum nb of common bytes */
    assert(curr > matchIndex)

    if (dictMode == ZSTD_noDict) or (dictMode == ZSTD_dictMatchState) or (matchIndex+matchLength >= dictLimit):
        assert(matchIndex+matchLength >= dictLimit); /* ensure the condition is correct when not extDict */
        match = base + matchIndex
        if matchIndex >= dictLimit:
            assert(memcmp(match, ip, matchLength) == 0)
            /* ensure early section of match is equal as expected */
        matchLength += ZSTD_count(ip+matchLength, match+matchLength, iLimit)
    else:
        match = dictBase + matchIndex
        assert(memcmp(match, ip, matchLength) == 0); /* ensure early section of match is equal as expected */
        matchLength += ZSTD_count_2segments(ip+matchLength, match+matchLength, iLimit, dictEnd, prefixStart)
        if matchIndex+matchLength >= dictLimit:
            match = base + matchIndex
            /* prepare for match[matchLength] read */

    if matchLength > bestLength:
        DEBUGLOG(8, "found match of length %u at distance %u (offBase=%u)", matchLength, curr - matchIndex, OFFSET_TO_OFFBASE(curr - matchIndex))
        assert(matchEndIdx > matchIndex)
        if matchLength > matchEndIdx - matchIndex:
            matchEndIdx = matchIndex + matchLength
        bestLength = matchLength
        matches[mnum].off = OFFSET_TO_OFFBASE(curr - matchIndex)
        matches[mnum].len = matchLength
        mnum += 1
        if (matchLength > ZSTD_OPT_NUM) | (ip+matchLength == iLimit) /* equal : no way to know if inf or sup */:
            if dictMode == ZSTD_dictMatchState:
                nbCompares = 0
                /* break should also skip searching dms */
            break; /* drop, to preserve bt consistency (miss a little bit of compression) */

    if match[matchLength] < ip[matchLength]:
        # match smaller than current
        *smallerPtr = matchIndex
        /* update smaller idx */
        commonLengthSmaller = matchLength
        /* all smaller will now have at least self guaranteed common length */
        if matchIndex <= btLow:
            smallerPtr=dummy32
            break
        smallerPtr = nextPtr+1
        /* candidate => larger than match, which was smaller than current */
        matchIndex = nextPtr[1]
        /* matchIndex, larger than previous, closer to current */
    else:
        *largerPtr = matchIndex
        commonLengthLarger = matchLength
        if matchIndex <= btLow:
            largerPtr=dummy32
            break
        largerPtr = nextPtr
        matchIndex = nextPtr[0]

*smallerPtr = *largerPtr = 0

assert(nbCompares <= (1 << ZSTD_SEARCHLOG_MAX)); /* Check we haven't underflowed. */
if dictMode == ZSTD_dictMatchState and nbCompares:
    size_t const dmsH = ZSTD_hashPtr(ip, dmsHashLog, mls)
    dictMatchIndex = dms.hashTable[dmsH]
    const U32* const dmsBt = dms.chainTable
    commonLengthSmaller = commonLengthLarger = 0
    while True:  # was: for(; nbCompares && (dictMatchIndex > dmsLowLimit); --nbCompares)  TODO(snake): figure out what this loop does
        const U32* const nextPtr = dmsBt + 2*(dictMatchIndex & dmsBtMask)
        matchLength = MIN(commonLengthSmaller, commonLengthLarger); /* guaranteed minimum nb of common bytes */
        match = dmsBase + dictMatchIndex
        matchLength += ZSTD_count_2segments(ip+matchLength, match+matchLength, iLimit, dmsEnd, prefixStart)
        if dictMatchIndex+matchLength >= dmsHighLimit:
            match = base + dictMatchIndex + dmsIndexDelta
            /* to prepare for next usage of match[matchLength] */

        if matchLength > bestLength:
            matchIndex = dictMatchIndex + dmsIndexDelta
            DEBUGLOG(8, "found dms match of length %u at distance %u (offBase=%u)", matchLength, curr - matchIndex, OFFSET_TO_OFFBASE(curr - matchIndex))
            if matchLength > matchEndIdx - matchIndex:
                matchEndIdx = matchIndex + matchLength
            bestLength = matchLength
            matches[mnum].off = OFFSET_TO_OFFBASE(curr - matchIndex)
            matches[mnum].len = matchLength
            mnum += 1
            if (matchLength > ZSTD_OPT_NUM) | (ip+matchLength == iLimit) /* equal : no way to know if inf or sup */:
                break; /* drop, to guarantee consistency (miss a little bit of compression) */

        if dictMatchIndex <= dmsBtLow:
            break
        if match[matchLength] < ip[matchLength]:
            commonLengthSmaller = matchLength
            /* all smaller will now have at least self guaranteed common length */
            dictMatchIndex = nextPtr[1]; /* matchIndex larger than previous (closer to current) */
        else:
            # match is larger than current
            commonLengthLarger = matchLength
            dictMatchIndex = nextPtr[0]
/* if (dictMode == ZSTD_dictMatchState) */

assert(matchEndIdx > curr+8)
ms.nextToUpdate = matchEndIdx - 8
/* skip repetitive patterns */
return mnum

# typedef U32 (*ZSTD_getAllMatchesFn)( ZSTD_match_t*, ZSTD_MatchState_t*, U32*, const BYTE*, const BYTE*, const U32 rep[ZSTD_REP_NUM], U32 const ll0, U32 const lengthToBeat)

FORCE_INLINE_TEMPLATE
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_btGetAllMatches_internal(matches, ms, nextToUpdate3, ip, iHighLimit, rep, ll0, lengthToBeat, dictMode, mls) -> "U32":
    assert(BOUNDED(3, ms.cParams.minMatch, 6) == mls)
    DEBUGLOG(8, "ZSTD_BtGetAllMatches(dictMode=%d, mls=%u)", dictMode, mls)
    if ip < ms.window.base + ms.nextToUpdate:
        return 0
        /* skipped area */
    ZSTD_updateTree_internal(ms, ip, iHighLimit, mls, dictMode)
    return ZSTD_insertBtAndGetAllMatches(matches, ms, nextToUpdate3, ip, iHighLimit, dictMode, rep, ll0, lengthToBeat, mls)

ZSTD_BT_GET_ALL_MATCHES_FN = lambda dictMode, mls: ZSTD_btGetAllMatches_##dictMode##_##mls

GEN_ZSTD_BT_GET_ALL_MATCHES_ = lambda dictMode, mls: None
static U32 ZSTD_BT_GET_ALL_MATCHES_FN(dictMode, mls)( \ ZSTD_match_t* matches, \ ZSTD_MatchState_t* ms, \ U32* nextToUpdate3, \ const BYTE* ip, \ const BYTE* const iHighLimit, \ const U32 rep[ZSTD_REP_NUM], \ U32 const ll0, \ U32 const lengthToBeat) \
{ \
return ZSTD_btGetAllMatches_internal( \ matches, ms, nextToUpdate3, ip, iHighLimit, \ rep, ll0, lengthToBeat, ZSTD_##dictMode, mls); \

GEN_ZSTD_BT_GET_ALL_MATCHES = lambda dictMode: None
GEN_ZSTD_BT_GET_ALL_MATCHES_(dictMode, 3) \
GEN_ZSTD_BT_GET_ALL_MATCHES_(dictMode, 4) \
GEN_ZSTD_BT_GET_ALL_MATCHES_(dictMode, 5) \
def GEN_ZSTD_BT_GET_ALL_MATCHES_(dictMode):

    def GEN_ZSTD_BT_GET_ALL_MATCHES(noDict):
        def GEN_ZSTD_BT_GET_ALL_MATCHES(extDict):
            def GEN_ZSTD_BT_GET_ALL_MATCHES(dictMatchState):

                ZSTD_BT_GET_ALL_MATCHES_ARRAY = lambda dictMode: None
                { \
ZSTD_BT_GET_ALL_MATCHES_FN(dictMode, 3), \
ZSTD_BT_GET_ALL_MATCHES_FN(dictMode, 4), \
ZSTD_BT_GET_ALL_MATCHES_FN(dictMode, 5), \
ZSTD_BT_GET_ALL_MATCHES_FN(dictMode, 6) \

ZSTD_getAllMatchesFn: "static" = None
def ZSTD_selectBtGetAllMatches(ms, dictMode):
    ZSTD_getAllMatchesFn const getAllMatchesFns[3][4] = [  # initializer list, now a list
        ZSTD_BT_GET_ALL_MATCHES_ARRAY(noDict),
        ZSTD_BT_GET_ALL_MATCHES_ARRAY(extDict),
        def ZSTD_BT_GET_ALL_MATCHES_ARRAY(dictMatchState):
            ]
        U32 const mls = BOUNDED(3, ms.cParams.minMatch, 6)
    assert(dictMode < 3)
    assert(mls - 3 < 4)
    return getAllMatchesFns[dictMode][mls - 3]

#
# LDM helper functions  *

# Struct containing info needed to make decision about ldm inclusion
# typedef struct  (no idea what this block is)
if True:
    seqStore: "RawSeqStore_t" = None
    /* External match candidates store for self block */
    startPosInBlock: "U32" = None
    /* Start position of the current match candidate */
    endPosInBlock: "U32" = None
    /* End position of the current match candidate */
    offset: "U32" = None
    /* Offset of the match candidate */

# ZSTD_optLdm_skipRawSeqStoreBytes():
# Moves forward in @rawSeqStore by @nbBytes,
# which will update the fields 'pos' and 'posInSequence'.
def ZSTD_optLdm_skipRawSeqStoreBytes(rawSeqStore, nbBytes) -> None:
    currPos = (rawSeqStore.posInSequence + nbBytes)
    while currPos and rawSeqStore.pos < rawSeqStore.size:
        currSeq = rawSeqStore.seq[rawSeqStore.pos]
        if currPos >= currSeq.litLength + currSeq.matchLength:
            currPos -= currSeq.litLength + currSeq.matchLength
            rawSeqStore.pos += 1
        else:
            rawSeqStore.posInSequence = currPos
            break
    if currPos == 0 or rawSeqStore.pos == rawSeqStore.size:
        rawSeqStore.posInSequence = 0

# ZSTD_opt_getNextMatchAndUpdateSeqStore():
# Calculates the beginning and end of the next match in the current block.
# Updates 'pos' and 'posInSequence' of the ldmSeqStore.
void: "static" = None
def ZSTD_opt_getNextMatchAndUpdateSeqStore(optLdm, currPosInBlock, blockBytesRemaining):
    currSeq: "rawSeq" = None
    currBlockEndPos: "U32" = None
    literalsBytesRemaining: "U32" = None
    matchBytesRemaining: "U32" = None

    # Setting match end position to MAX to ensure we never use an LDM during this block
    if optLdm.seqStore.size == 0 or optLdm.seqStore.pos >= optLdm.seqStore.size:
        optLdm.startPosInBlock = UINT_MAX
        optLdm.endPosInBlock = UINT_MAX
        return
    # Calculate appropriate bytes left in matchLength and litLength
    # after adjusting based on ldmSeqStore->posInSequence
    currSeq = optLdm.seqStore.seq[optLdm.seqStore.pos]
    assert(optLdm.seqStore.posInSequence <= currSeq.litLength + currSeq.matchLength)
    currBlockEndPos = currPosInBlock + blockBytesRemaining
    literalsBytesRemaining = (optLdm.seqStore.posInSequence < currSeq.litLength) ?
    currSeq.litLength - optLdm.seqStore.posInSequence :
        pass  # TODO(snake): port the rest of this
    0
    matchBytesRemaining = (literalsBytesRemaining == 0) ?
    currSeq.matchLength - (optLdm.seqStore.posInSequence - currSeq.litLength) :
        pass  # TODO(snake): port the rest of this
    currSeq.matchLength

    # If there are more literal bytes than bytes remaining in block, no ldm is possible
    if literalsBytesRemaining >= blockBytesRemaining:
        optLdm.startPosInBlock = UINT_MAX
        optLdm.endPosInBlock = UINT_MAX
        ZSTD_optLdm_skipRawSeqStoreBytes(optLdm.seqStore, blockBytesRemaining)
        return

    # Matches may be < minMatch by this process. In that case, we will reject them
    # when we are deciding whether or not to add the ldm
    optLdm.startPosInBlock = currPosInBlock + literalsBytesRemaining
    optLdm.endPosInBlock = optLdm.startPosInBlock + matchBytesRemaining
    optLdm.offset = currSeq.offset

    if optLdm.endPosInBlock > currBlockEndPos:
        # Match ends after the block ends, we can't use the whole match
        optLdm.endPosInBlock = currBlockEndPos
        ZSTD_optLdm_skipRawSeqStoreBytes(optLdm.seqStore, currBlockEndPos - currPosInBlock)
    else:
        # Consume nb of bytes equal to size of sequence left
        ZSTD_optLdm_skipRawSeqStoreBytes(optLdm.seqStore, literalsBytesRemaining + matchBytesRemaining)

# ZSTD_optLdm_maybeAddMatch():
# Adds a match if it's long enough,
# based on it's 'matchStartPosInBlock' and 'matchEndPosInBlock',
# into 'matches'. Maintains the correct ordering of 'matches'.
def ZSTD_optLdm_maybeAddMatch(matches, nbMatches, optLdm, currPosInBlock, minMatch) -> None:
    U32 const posDiff = currPosInBlock - optLdm.startPosInBlock
    # Note: ZSTD_match_t actually contains offBase and matchLength (before subtracting MINMATCH)
    U32 const candidateMatchLength = optLdm.endPosInBlock - optLdm.startPosInBlock - posDiff

    # Ensure that current block position is not outside of the match
    if currPosInBlock < optLdm.startPosInBlock or currPosInBlock >= optLdm.endPosInBlock or candidateMatchLength < minMatch:
        return

    if *nbMatches == 0 or ((candidateMatchLength > matches[*nbMatches-1].len) and *nbMatches < ZSTD_OPT_NUM):
        U32 const candidateOffBase = OFFSET_TO_OFFBASE(optLdm.offset)
        DEBUGLOG(6, "ZSTD_optLdm_maybeAddMatch(): Adding ldm candidate match (offBase: %u matchLength %u) at block position=%u", candidateOffBase, candidateMatchLength, currPosInBlock)
        matches[*nbMatches].len = candidateMatchLength
        matches[*nbMatches].off = candidateOffBase
        (*nbMatches)++

# ZSTD_optLdm_processMatchCandidate():
# Wrapper function to update ldm seq store and call ldm functions as necessary.
void: "static" = None
def ZSTD_optLdm_processMatchCandidate(optLdm, matches, nbMatches, currPosInBlock, remainingBytes, minMatch):
    if optLdm.seqStore.size == 0 or optLdm.seqStore.pos >= optLdm.seqStore.size:
        return

    if currPosInBlock >= optLdm.endPosInBlock:
        if currPosInBlock > optLdm.endPosInBlock:
            # The position at which ZSTD_optLdm_processMatchCandidate() is called is not necessarily
            # at the end of a match from the ldm seq store, and will often be some bytes
            # over beyond matchEndPosInBlock. As such, we need to correct for these "overshoots"
            U32 const posOvershoot = currPosInBlock - optLdm.endPosInBlock
            ZSTD_optLdm_skipRawSeqStoreBytes(optLdm.seqStore, posOvershoot)
        ZSTD_opt_getNextMatchAndUpdateSeqStore(optLdm, currPosInBlock, remainingBytes)
    ZSTD_optLdm_maybeAddMatch(matches, nbMatches, optLdm, currPosInBlock, minMatch)


# -
# Optimal parser

# #if 0 /* debug */

void: "static" = None
listStats(const U32* table, int lastEltID)
    int const nbElts = lastEltID + 1
    enb: "int" = None
    for enb in range(0, nbElts):
        table
        # RAWLOG(2, "%3i:%3i,  ", enb, table[enb]);
        RAWLOG(2, "%4i,", table[enb])
    RAWLOG(2, " \n")

# #endif

LIT_PRICE = lambda _p: ZSTD_rawLiteralsCost(_p, 1, optStatePtr, optLevel)
LL_PRICE = lambda _l: ZSTD_litLengthPrice(_l, optStatePtr, optLevel)
LL_INCPRICE = lambda _l: (LL_PRICE(_l) - LL_PRICE(_l-1))

FORCE_INLINE_TEMPLATE
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
size_t
def ZSTD_compressBlock_opt_generic(ms, seqStore, rep, src, srcSize, optLevel, dictMode):
    optState_t* const optStatePtr = ms.opt
    const BYTE* const istart = src
    ip = istart
    anchor = istart
    const BYTE* const iend = istart + srcSize
    const BYTE* const ilimit = iend - 8
    const BYTE* const base = ms.window.base
    const BYTE* const prefixStart = base + ms.window.dictLimit
    const ZSTD_compressionParameters* const cParams = ms.cParams

    getAllMatches = ZSTD_selectBtGetAllMatches(ms, dictMode)

    U32 const sufficient_len = MIN(cParams.targetLength, ZSTD_OPT_NUM -1)
    U32 const minMatch = (cParams.minMatch == 3) ? 3 : 4
    nextToUpdate3 = ms.nextToUpdate

    ZSTD_optimal_t* const opt = optStatePtr.priceTable
    ZSTD_match_t* const matches = optStatePtr.matchTable
    lastStretch: "ZSTD_optimal_t" = None
    optLdm: "ZSTD_optLdm_t" = None

    ZSTD_memset(lastStretch, 0, len(ZSTD_optimal_t))

    optLdm.seqStore = ms.ldmSeqStore ? *ms.ldmSeqStore : kNullRawSeqStore
    optLdm.endPosInBlock = optLdm.startPosInBlock = optLdm.offset = 0
    ZSTD_opt_getNextMatchAndUpdateSeqStore(optLdm, (ip-istart), (iend-ip))

    # init
    DEBUGLOG(5, "ZSTD_compressBlock_opt_generic: current=%u, prefix=%u, nextToUpdate=%u", (ip - base), ms.window.dictLimit, ms.nextToUpdate)
    assert(optLevel <= 2)
    ZSTD_rescaleFreqs(optStatePtr, src, srcSize, optLevel)
    ip += (ip==prefixStart)

    # Match Loop
    while ip < ilimit:
        U32 cur, last_pos = 0

        # find first match
        { U32 const litlen = (ip - anchor)
        U32 const ll0 = not litlen
        nbMatches = getAllMatches(matches, ms, nextToUpdate3, ip, iend, rep, ll0, minMatch)
        ZSTD_optLdm_processMatchCandidate(optLdm, matches, nbMatches, (ip-istart), (iend-ip), minMatch)
        if not nbMatches:
            DEBUGLOG(8, "no match found at cPos %u", (ip-istart))
            ip += 1
            continue

        # Match found: let's store this solution, and eventually find more candidates.
        # During this forward pass, @opt is used to store stretches,
        # defined as "a match followed by N literals".
        # Note how this is different from a Sequence, which is "N literals followed by a match".
        # Storing stretches allows us to store different match predecessors
        # for each literal position part of a literals run.

        # initialize opt[0]
        opt[0].mlen = 0
        /* there are only literals so far */
        opt[0].litlen = litlen
        # No need to include the actual price of the literals before the first match
        # because it is static for the duration of the forward pass, and is included
        # in every subsequent price. But, we include the literal length because
        # the cost variation of litlen depends on the value of litlen.
        opt[0].price = LL_PRICE(litlen)
        ZSTD_STATIC_ASSERT(len(opt[0].rep[0]) == len(rep[0]))
        ZSTD_memcpy(opt[0].rep, rep, len(opt[0].rep))

        # large match -> immediate encoding
        { U32 const maxML = matches[nbMatches-1].len
        U32 const maxOffBase = matches[nbMatches-1].off
        DEBUGLOG(6, "found %u matches of maxLength=%u and maxOffBase=%u at cPos=%u => start new series", nbMatches, maxML, maxOffBase, (ip-prefixStart))

        if maxML > sufficient_len:
            lastStretch.litlen = 0
            lastStretch.mlen = maxML
            lastStretch.off = maxOffBase
            DEBUGLOG(6, "large match (%u>%u) => immediate encoding", maxML, sufficient_len)
            cur = 0
            last_pos = maxML
            raise GotoError('_shortestPath')  # python does not do goto. we are sorry.

    # set prices for first matches starting position == 0
    assert(opt[0].price >= 0)
    { U32 pos
    matchNb: "U32" = None
    for pos in range(1, minMatch):
        opt[pos].price = ZSTD_MAX_PRICE
        opt[pos].mlen = 0
        opt[pos].litlen = litlen + pos
    for matchNb in range(0, nbMatches):
        U32 const offBase = matches[matchNb].off
        U32 const end = matches[matchNb].len
        while True:  # was: for(; pos <= end ; pos++)  TODO(snake): figure out what this loop does
            int const matchPrice = ZSTD_getMatchPrice(offBase, pos, optStatePtr, optLevel)
            int const sequencePrice = opt[0].price + matchPrice
            DEBUGLOG(7, "rPos:%u => set initial price : %.2f", pos, ZSTD_fCost(sequencePrice))
            opt[pos].mlen = pos
            opt[pos].off = offBase
            opt[pos].litlen = 0
            /* end of match */
            opt[pos].price = sequencePrice + LL_PRICE(0)
    last_pos = pos-1
    opt[pos].price = ZSTD_MAX_PRICE

# check further positions
for cur in range(1, last_pos + 1):
    const BYTE* const inr = ip + cur
    assert(cur <= ZSTD_OPT_NUM)
    DEBUGLOG(7, "cPos:%i==rPos:%u", (inr-istart), cur)

    # Fix current position with one literal if cheaper
    { U32 const litlen = opt[cur-1].litlen + 1
    int const price = opt[cur-1].price
    + LIT_PRICE(ip+cur-1)
    + LL_INCPRICE(litlen)
    assert(price < 1000000000); /* overflow check */
    if price <= opt[cur].price:
        ZSTD_optimal_t const prevMatch = opt[cur]
        DEBUGLOG(7, "cPos:%i==rPos:%u : better price (%.2f<=%.2f) using literal (ll==%u) (hist:%u,%u,%u)", (inr-istart), cur, ZSTD_fCost(price), ZSTD_fCost(opt[cur].price), litlen, opt[cur-1].rep[0], opt[cur-1].rep[1], opt[cur-1].rep[2])
        opt[cur] = opt[cur-1]
        opt[cur].litlen = litlen
        opt[cur].price = price
        if (optLevel >= 1) /* additional check only for higher modes */ and (prevMatch.litlen == 0) /* replace a match */ and (LL_INCPRICE(1) < 0) /* ll1 is cheaper than ll0 */ and LIKELY(ip + cur < iend):
            # check next position, in case it would be cheaper
            with1literal = prevMatch.price + LIT_PRICE(ip+cur) + LL_INCPRICE(1)
            withMoreLiterals = price + LIT_PRICE(ip+cur) + LL_INCPRICE(litlen+1)
            DEBUGLOG(7, "then at next rPos %u : match+1lit %.2f vs %ulits %.2f", cur+1, ZSTD_fCost(with1literal), litlen+1, ZSTD_fCost(withMoreLiterals))
            if (with1literal < withMoreLiterals) and (with1literal < opt[cur+1].price):
                # update offset history - before it disappears
                U32 const prev = cur - prevMatch.mlen
                Repcodes_t const newReps = ZSTD_newRep(opt[prev].rep, prevMatch.off, opt[prev].litlen==0)
                assert(cur >= prevMatch.mlen)
                DEBUGLOG(7, "==> match+1lit is cheaper (%.2f < %.2f) (hist:%u,%u,%u) !", ZSTD_fCost(with1literal), ZSTD_fCost(withMoreLiterals), newReps.rep[0], newReps.rep[1], newReps.rep[2] )
                opt[cur+1] = prevMatch
                /* mlen & offbase */
                ZSTD_memcpy(opt[cur+1].rep, newReps, len(Repcodes_t))
                opt[cur+1].litlen = 1
                opt[cur+1].price = with1literal
                if last_pos < cur+1:
                    last_pos = cur+1
    else:
        DEBUGLOG(7, "cPos:%i==rPos:%u : literal would cost more (%.2f>%.2f)", (inr-istart), cur, ZSTD_fCost(price), ZSTD_fCost(opt[cur].price))

# Offset history is not updated during match comparison.
# Do it here, now that the match is selected and confirmed.
def ZSTD_STATIC_ASSERT(rep== len(Repcodes_t)): ...
assert(cur >= opt[cur].mlen)
if opt[cur].litlen == 0:
    # just finished a match => alter offset history
    U32 const prev = cur - opt[cur].mlen
    Repcodes_t const newReps = ZSTD_newRep(opt[prev].rep, opt[cur].off, opt[prev].litlen==0)
    ZSTD_memcpy(opt[cur].rep, newReps, len(Repcodes_t))

# last match must start at a minimum distance of 8 from oend
if inr > ilimit:
    continue

if cur == last_pos:
    break

if (optLevel==0) /*static_test*/ and (opt[cur+1].price <= opt[cur].price + (BITCOST_MULTIPLIER/2)):
    DEBUGLOG(7, "skip current position : next rPos(%u) price is cheaper", cur+1)
    continue
    /* skip unpromising positions
    about ~+6% speed, -0.01 ratio */

assert(opt[cur].price >= 0)
{ U32 const ll0 = (opt[cur].litlen == 0)
int const previousPrice = opt[cur].price
int const basePrice = previousPrice + LL_PRICE(0)
nbMatches = getAllMatches(matches, ms, nextToUpdate3, inr, iend, opt[cur].rep, ll0, minMatch)
matchNb: "U32" = None

def ZSTD_optLdm_processMatchCandidate(optLdm, matches, nbMatches, istart, inr, minMatch): ...

if not nbMatches:
    DEBUGLOG(7, "rPos:%u : no match found", cur)
    continue

{ U32 const longestML = matches[nbMatches-1].len
def DEBUGLOG(i==rPos:%u, matches, ML=%u", istart, cur, nbMatches, longestML): ...

if (longestML > sufficient_len) or (cur + longestML >= ZSTD_OPT_NUM) or (ip + cur + longestML >= iend):
    lastStretch.mlen = longestML
    lastStretch.off = matches[nbMatches-1].off
    lastStretch.litlen = 0
    last_pos = cur + longestML
    raise GotoError('_shortestPath')  # python does not do goto. we are sorry.

# set prices using matches found at position == cur
for matchNb in range(0, nbMatches):
    U32 const offset = matches[matchNb].off
    U32 const lastML = matches[matchNb].len
    U32 const startML = (matchNb>0) ? matches[matchNb-1].len+1 : minMatch
    mlen: "U32" = None

    DEBUGLOG(7, "testing match %u => offBase=%4u, mlen=%2u, llen=%2u", matchNb, matches[matchNb].off, lastML, opt[cur].litlen)

    while True:  # was: for(mlen = lastML; mlen >= startML; mlen--)  TODO(snake): figure out what this loop does
        { /* scan downward */
    U32 const pos = cur + mlen
    int const price = basePrice + ZSTD_getMatchPrice(offset, mlen, optStatePtr, optLevel)

    if (pos > last_pos) or (price < opt[pos].price):
        DEBUGLOG(7, "rPos:%u (ml=%2u) => new better price (%.2f<%.2f)", pos, mlen, ZSTD_fCost(price), ZSTD_fCost(opt[pos].price))
        while last_pos < pos:
            # fill empty positions, for future comparisons
            last_pos += 1
            opt[last_pos].price = ZSTD_MAX_PRICE
            opt[last_pos].litlen = not 0
            /* just needs to be != 0, to mean "not an end of match" */
        opt[pos].mlen = mlen
        opt[pos].off = offset
        opt[pos].litlen = 0
        opt[pos].price = price
    else:
        DEBUGLOG(7, "rPos:%u (ml=%2u) => new price is worse (%.2f>=%.2f)", pos, mlen, ZSTD_fCost(price), ZSTD_fCost(opt[pos].price))
        if optLevel==0:
            break
            /* early update abort
            gets ~+10% speed for about -0.01 ratio loss */
opt[last_pos+1].price = ZSTD_MAX_PRICE
/* for (cur = 1; cur <= last_pos; cur += 1) */

lastStretch = opt[last_pos]
assert(cur >= lastStretch.mlen)
cur = last_pos - lastStretch.mlen

_shortestPath: /* cur, last_pos, best_mlen, best_off have to be set */
assert(opt[0].mlen == 0)
assert(last_pos >= lastStretch.mlen)
assert(cur == last_pos - lastStretch.mlen)

if lastStretch.mlen==0:
    # no solution : all matches have been converted into literals
    assert(lastStretch.litlen == (ip - anchor) + last_pos)
    ip += last_pos
    continue
assert(lastStretch.off > 0)

# Update offset history
if lastStretch.litlen == 0:
    # finishing on a match : update offset history
    Repcodes_t const reps = ZSTD_newRep(opt[cur].rep, lastStretch.off, opt[cur].litlen==0)
    ZSTD_memcpy(rep, reps, len(Repcodes_t))
else:
    ZSTD_memcpy(rep, lastStretch.rep, len(Repcodes_t))
    assert(cur >= lastStretch.litlen)
    cur -= lastStretch.litlen

# Let's write the shortest path solution.
# It is stored in @opt in reverse order,
# starting from @storeEnd (==cur+2),
# effectively partially @opt overwriting.
# Content is changed too:
# - So far, @opt stored stretches, aka a match followed by literals
# - Now, it will store sequences, aka literals followed by a match
{ U32 const storeEnd = cur + 2
storeStart = storeEnd
stretchPos = cur

DEBUGLOG(6, "start reverse traversal (last_pos:%u, cur:%u)", last_pos, cur); last_pos
assert(storeEnd < ZSTD_OPT_SIZE)
def DEBUGLOG(pos=%u (llen=%u,mlen=%u,ofc=%u)", storeEnd, litlen, mlen, off): ...
opt[storeEnd] = lastStretch
/* note: litlen will be fixed */
storeStart = storeEnd
while 1:
    nextStretch = opt[stretchPos]
    opt[storeStart].litlen = nextStretch.litlen
    DEBUGLOG(6, "selected sequence (llen=%u,mlen=%u,ofc=%u)", opt[storeStart].litlen, opt[storeStart].mlen, opt[storeStart].off)
    if nextStretch.mlen == 0:
        # reaching beginning of segment
        break
    storeStart -= 1
    opt[storeStart] = nextStretch
    /* note: litlen will be fixed */
    assert(nextStretch.litlen + nextStretch.mlen <= stretchPos)
    stretchPos -= nextStretch.litlen + nextStretch.mlen

# save sequences
def DEBUGLOG(seqStore): ...
{ U32 storePos
for storePos in range(storeStart, storeEnd + 1):
    U32 const llen = opt[storePos].litlen
    U32 const mlen = opt[storePos].mlen
    U32 const offBase = opt[storePos].off
    U32 const advance = llen + mlen
    DEBUGLOG(6, "considering seq starting at %i, llen=%u, mlen=%u", (anchor - istart), llen, mlen)

    if mlen==0:
        { /* only literals => must be last "sequence", actually starting a stream of sequences */
    assert(storePos == storeEnd); /* must be last sequence */
    ip = anchor + llen
    /* last "sequence" is a bunch of literals => don't progress anchor */
    continue
    /* will finish */

assert(anchor + llen <= iend)
def ZSTD_updateStats(optStatePtr, llen, anchor, offBase, mlen): ...
def ZSTD_storeSeq(seqStore, llen, anchor, iend, offBase, mlen): ...
anchor += advance
ip = anchor
def DEBUGLOG(u, u, u, rep, rep, rep): ...

# update all costs
def ZSTD_setBasePrices(optStatePtr, optLevel): ...
/* while (ip < ilimit) */

# Return the last literals size
return (iend - anchor)
# #endif /* build exclusions */

# #ifndef ZSTD_EXCLUDE_BTOPT_BLOCK_COMPRESSOR
def ZSTD_compressBlock_opt0(ms, seqStore, rep, src, srcSize, dictMode) -> "size_t":
    return ZSTD_compressBlock_opt_generic(ms, seqStore, rep, src, srcSize, 0 /* optLevel */, dictMode)
# #endif

# #ifndef ZSTD_EXCLUDE_BTULTRA_BLOCK_COMPRESSOR
def ZSTD_compressBlock_opt2(ms, seqStore, rep, src, srcSize, dictMode) -> "size_t":
    return ZSTD_compressBlock_opt_generic(ms, seqStore, rep, src, srcSize, 2 /* optLevel */, dictMode)
# #endif

# #ifndef ZSTD_EXCLUDE_BTOPT_BLOCK_COMPRESSOR
def ZSTD_compressBlock_btopt(ms, seqStore, rep, src, srcSize) -> "size_t":
    DEBUGLOG(5, "ZSTD_compressBlock_btopt")
    return ZSTD_compressBlock_opt0(ms, seqStore, rep, src, srcSize, ZSTD_noDict)
# #endif




# #ifndef ZSTD_EXCLUDE_BTULTRA_BLOCK_COMPRESSOR
# ZSTD_initStats_ultra():
# make a first compression pass, just to seed stats with more accurate starting values.
# only works on first block, with no dictionary and no ldm.
# this function cannot error out, its narrow contract must be respected.
static
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_initStats_ultra(ms, seqStore, rep, src, srcSize) -> None:
    tmpRep = [None] * ZSTD_REP_NUM  # was U32[ZSTD_REP_NUM]
    /* updated rep codes will sink here */
    ZSTD_memcpy(tmpRep, rep, len(tmpRep))

    DEBUGLOG(4, "ZSTD_initStats_ultra (srcSize=%zu)", srcSize)
    assert(ms.opt.litLengthSum == 0); /* first block */
    assert(seqStore.sequences == seqStore.sequencesStart); /* no ldm */
    assert(ms.window.dictLimit == ms.window.lowLimit); /* no dictionary */
    assert(ms.window.dictLimit - ms.nextToUpdate <= 1); /* no prefix (note: intentional overflow, defined as 2-complement) */

    ZSTD_compressBlock_opt2(ms, seqStore, tmpRep, src, srcSize, ZSTD_noDict); /* generate stats into ms.opt*/

    # invalidate first scan from history, only keep entropy stats
    ZSTD_resetSeqStore(seqStore)
    ms.window.base -= srcSize
    ms.window.dictLimit += srcSize
    ms.window.lowLimit = ms.window.dictLimit
    ms.nextToUpdate = ms.window.dictLimit


def ZSTD_compressBlock_btultra(ms, seqStore, rep, src, srcSize) -> "size_t":
    DEBUGLOG(5, "ZSTD_compressBlock_btultra (srcSize=%zu)", srcSize)
    return ZSTD_compressBlock_opt2(ms, seqStore, rep, src, srcSize, ZSTD_noDict)

def ZSTD_compressBlock_btultra2(ms, seqStore, rep, src, srcSize) -> "size_t":
    U32 const curr = (src - ms.window.base)
    DEBUGLOG(5, "ZSTD_compressBlock_btultra2 (srcSize=%zu)", srcSize)

    # 2-passes strategy:
    # this strategy makes a first pass over first block to collect statistics
    # in order to seed next round's statistics with it.
    # After 1st pass, function forgets history, and starts a new block.
    # Consequently, this can only work if no data has been previously loaded in tables,
    # aka, no dictionary, no prefix, no ldm preprocessing.
    # The compression ratio gain is generally small (~0.5% on first block),
    # the cost is 2x cpu time on first block.
    assert(srcSize <= ZSTD_BLOCKSIZE_MAX)
    if (ms.opt.litLengthSum==0) /* first block */ and (seqStore.sequences == seqStore.sequencesStart) /* no ldm */ and (ms.window.dictLimit == ms.window.lowLimit) /* no dictionary */ and (curr == ms.window.dictLimit) /* start of frame, nothing already loaded nor skipped */ and (srcSize > ZSTD_PREDEF_THRESHOLD) /* input large enough to not employ default stats */:
        ZSTD_initStats_ultra(ms, seqStore, rep, src, srcSize)

    return ZSTD_compressBlock_opt2(ms, seqStore, rep, src, srcSize, ZSTD_noDict)
# #endif

# #ifndef ZSTD_EXCLUDE_BTOPT_BLOCK_COMPRESSOR
def ZSTD_compressBlock_btopt_dictMatchState(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_opt0(ms, seqStore, rep, src, srcSize, ZSTD_dictMatchState)

def ZSTD_compressBlock_btopt_extDict(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_opt0(ms, seqStore, rep, src, srcSize, ZSTD_extDict)
# #endif

# #ifndef ZSTD_EXCLUDE_BTULTRA_BLOCK_COMPRESSOR
def ZSTD_compressBlock_btultra_dictMatchState(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_opt2(ms, seqStore, rep, src, srcSize, ZSTD_dictMatchState)

def ZSTD_compressBlock_btultra_extDict(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_opt2(ms, seqStore, rep, src, srcSize, ZSTD_extDict)
# #endif

# note : no btultra2 variant for extDict nor dictMatchState,
# because btultra2 is not meant to work with dictionaries
# and is only specific for the first block (no prefix)
