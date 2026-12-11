# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstd_lazy.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstd_lazy.c` (2244 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Goku would have wanted this.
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
from zstd_lazy import *  # noqa: F403 (it is fine)
from ...common.bits.h_.__ZSTD_countTrailingZeros64__. import *  # noqa: F403 (it is fine)

# #if !defined(ZSTD_EXCLUDE_GREEDY_BLOCK_COMPRESSOR) \  (preprocessor? i barely know her)
or not defined(ZSTD_EXCLUDE_LAZY_BLOCK_COMPRESSOR) \
or not defined(ZSTD_EXCLUDE_LAZY2_BLOCK_COMPRESSOR) \
or not defined(ZSTD_EXCLUDE_BTLAZY2_BLOCK_COMPRESSOR)

kLazySkippingStep = 8


# -
# Binary Tree search

static
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_updateDUBT(ms, ip, iend, mls) -> None:
    const ZSTD_compressionParameters* const cParams = ms.cParams
    U32* const hashTable = ms.hashTable
    U32 const hashLog = cParams.hashLog

    U32* const bt = ms.chainTable
    U32 const btLog = cParams.chainLog - 1
    U32 const btMask = (1 << btLog) - 1

    const BYTE* const base = ms.window.base
    U32 const target = (ip - base)
    idx = ms.nextToUpdate

    if idx != target:
        DEBUGLOG(7, "ZSTD_updateDUBT, from %u to %u (dictLimit:%u)", idx, target, ms.window.dictLimit)
    assert(ip + 8 <= iend); /* condition for ZSTD_hashPtr */
    iend

    assert(idx >= ms.window.dictLimit); /* condition for valid base+idx */
    while True:  # was: for(; idx < target ; idx++)  TODO(snake): figure out what this loop does
        size_t const h = ZSTD_hashPtr(base + idx, hashLog, mls); /* assumption : ip + 8 <= iend */
        U32 const matchIndex = hashTable[h]

        U32* const nextCandidatePtr = bt + 2*(idx&btMask)
        U32* const sortMarkPtr = nextCandidatePtr + 1

        DEBUGLOG(8, "ZSTD_updateDUBT: insert %u", idx)
        hashTable[h] = idx
        /* Update Hash Table */
        *nextCandidatePtr = matchIndex
        /* update BT like a chain */
        *sortMarkPtr = ZSTD_DUBT_UNSORTED_MARK
    ms.nextToUpdate = target


# ZSTD_insertDUBT1() :
# sort one already inserted but unsorted position
# assumption : curr >= btlow == (curr - btmask)
# doesn't fail
static
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_insertDUBT1(ms, curr, inputEnd, nbCompares, btLow, dictMode) -> None:
    const ZSTD_compressionParameters* const cParams = ms.cParams
    U32* const bt = ms.chainTable
    U32 const btLog = cParams.chainLog - 1
    U32 const btMask = (1 << btLog) - 1
    commonLengthSmaller = 0, commonLengthLarger=0
    const BYTE* const base = ms.window.base
    const BYTE* const dictBase = ms.window.dictBase
    dictLimit = ms.window.dictLimit
    const BYTE* const ip = (curr>=dictLimit) ? base + curr : dictBase + curr
    const BYTE* const iend = (curr>=dictLimit) ? inputEnd : dictBase + dictLimit
    const BYTE* const dictEnd = dictBase + dictLimit
    const BYTE* const prefixStart = base + dictLimit
    match: "BYTE" = None
    smallerPtr = bt + 2*(curr&btMask)
    largerPtr = smallerPtr + 1
    matchIndex = *smallerPtr; /* self candidate is unsorted : next sorted candidate is reached through *smallerPtr, while *largerPtr contains previous unsorted candidate (which is already saved and can be overwritten) */
    dummy32: "U32" = None
    /* to be nullified at the end */
    U32 const windowValid = ms.window.lowLimit
    U32 const maxDistance = 1 << cParams.windowLog
    U32 const windowLow = (curr - windowValid > maxDistance) ? curr - maxDistance : windowValid


    DEBUGLOG(8, "ZSTD_insertDUBT1(%u) (dictLimit=%u, lowLimit=%u)", curr, dictLimit, windowLow)
    assert(curr >= btLow)
    assert(ip < iend); /* condition for ZSTD_count */

    while True:  # was: for(; nbCompares && (matchIndex > windowLow); --nbCompares)  TODO(snake): figure out what this loop does
        U32* const nextPtr = bt + 2*(matchIndex & btMask)
        matchLength = MIN(commonLengthSmaller, commonLengthLarger); /* guaranteed minimum nb of common bytes */
        assert(matchIndex < curr)
        # note : all candidates are now supposed sorted,
        # but it's still possible to have nextPtr[1] == ZSTD_DUBT_UNSORTED_MARK
        # when a real index has the same value as ZSTD_DUBT_UNSORTED_MARK

        if (dictMode != ZSTD_extDict) or (matchIndex+matchLength >= dictLimit) /* both in current segment*/ or (curr < dictLimit) /* both in extDict */:
            const BYTE* const mBase = ( (dictMode != ZSTD_extDict) or (matchIndex+matchLength >= dictLimit)) ?
            base : dictBase
            assert( (matchIndex+matchLength >= dictLimit) /* might be wrong if extDict is incorrectly set to 0 */ or (curr < dictLimit) )
            match = mBase + matchIndex
            matchLength += ZSTD_count(ip+matchLength, match+matchLength, iend)
        else:
            match = dictBase + matchIndex
            matchLength += ZSTD_count_2segments(ip+matchLength, match+matchLength, iend, dictEnd, prefixStart)
            if matchIndex+matchLength >= dictLimit:
                match = base + matchIndex
                /* preparation for next read of match[matchLength] */

        DEBUGLOG(8, "ZSTD_insertDUBT1: comparing %u with %u : found %u common bytes ", curr, matchIndex, matchLength)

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
    DEBUGLOG(8, "ZSTD_insertDUBT1: %u (>btLow=%u) is smaller : next => %u", matchIndex, btLow, nextPtr[1])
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
    DEBUGLOG(8, "ZSTD_insertDUBT1: %u (>btLow=%u) is larger => %u", matchIndex, btLow, nextPtr[0])
    largerPtr = nextPtr
    matchIndex = nextPtr[0]

*smallerPtr = *largerPtr = 0


static
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_DUBT_findBetterDictMatch(ms, ip, iend, offsetPtr, bestLength, nbCompares, mls, dictMode) -> "size_t":
    const ZSTD_MatchState_t * const dms = ms.dictMatchState
    const ZSTD_compressionParameters* const dmsCParams = dms.cParams
    const U32 * const dictHashTable = dms.hashTable
    U32 const hashLog = dmsCParams.hashLog
    size_t const h = ZSTD_hashPtr(ip, hashLog, mls)
    dictMatchIndex = dictHashTable[h]

    const BYTE* const base = ms.window.base
    const BYTE* const prefixStart = base + ms.window.dictLimit
    U32 const curr = (ip-base)
    const BYTE* const dictBase = dms.window.base
    const BYTE* const dictEnd = dms.window.nextSrc
    U32 const dictHighLimit = (dms.window.nextSrc - dms.window.base)
    U32 const dictLowLimit = dms.window.lowLimit
    U32 const dictIndexDelta = ms.window.lowLimit - dictHighLimit

    U32* const dictBt = dms.chainTable
    U32 const btLog = dmsCParams.chainLog - 1
    U32 const btMask = (1 << btLog) - 1
    U32 const btLow = (btMask >= dictHighLimit - dictLowLimit) ? dictLowLimit : dictHighLimit - btMask

    commonLengthSmaller = 0, commonLengthLarger=0

    dictMode
    assert(dictMode == ZSTD_dictMatchState)

    while True:  # was: for(; nbCompares && (dictMatchIndex > dictLowLimit); --nbCompares)  TODO(snake): figure out what this loop does
        U32* const nextPtr = dictBt + 2*(dictMatchIndex & btMask)
        matchLength = MIN(commonLengthSmaller, commonLengthLarger); /* guaranteed minimum nb of common bytes */
        match = dictBase + dictMatchIndex
        matchLength += ZSTD_count_2segments(ip+matchLength, match+matchLength, iend, dictEnd, prefixStart)
        if dictMatchIndex+matchLength >= dictHighLimit:
            match = base + dictMatchIndex + dictIndexDelta
            /* to prepare for next usage of match[matchLength] */

        if matchLength > bestLength:
            matchIndex = dictMatchIndex + dictIndexDelta
            if (4*(matchLength-bestLength)) > (ZSTD_highbit32(curr-matchIndex+1) - ZSTD_highbit32(offsetPtr[0]+1)):
                DEBUGLOG(9, "ZSTD_DUBT_findBetterDictMatch(%u) : found better match length %u -> %u and offsetCode %u -> %u (dictMatchIndex %u, matchIndex %u)", curr, bestLength, matchLength, (U32)*offsetPtr, OFFSET_TO_OFFBASE(curr - matchIndex), dictMatchIndex, matchIndex)
                bestLength = matchLength, *offsetPtr = OFFSET_TO_OFFBASE(curr - matchIndex)
            if ip+matchLength == iend:
                { /* reached end of input : ip[matchLength] is not valid, no way to know if it's larger or smaller than match */
            break; /* drop, to guarantee consistency (miss a little bit of compression) */

    if match[matchLength] < ip[matchLength]:
        if dictMatchIndex <= btLow:
            break
        commonLengthSmaller = matchLength
        /* all smaller will now have at least self guaranteed common length */
        dictMatchIndex = nextPtr[1]; /* matchIndex larger than previous (closer to current) */
    else:
        # match is larger than current
        if dictMatchIndex <= btLow:
            break
        commonLengthLarger = matchLength
        dictMatchIndex = nextPtr[0]

if bestLength >= MINMATCH:
    U32 const mIndex = curr - OFFBASE_TO_OFFSET(*offsetPtr); mIndex
    DEBUGLOG(8, "ZSTD_DUBT_findBetterDictMatch(%u) : found match of length %u and offsetCode %u (pos %u)", curr, bestLength, (U32)*offsetPtr, mIndex)
return bestLength



static
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_DUBT_findBestMatch(ms, ip, iend, offBasePtr, mls, dictMode) -> "size_t":
    const ZSTD_compressionParameters* const cParams = ms.cParams
    U32* const hashTable = ms.hashTable
    U32 const hashLog = cParams.hashLog
    size_t const h = ZSTD_hashPtr(ip, hashLog, mls)
    matchIndex = hashTable[h]

    const BYTE* const base = ms.window.base
    U32 const curr = (ip-base)
    U32 const windowLow = ZSTD_getLowestMatchIndex(ms, curr, cParams.windowLog)

    U32* const bt = ms.chainTable
    U32 const btLog = cParams.chainLog - 1
    U32 const btMask = (1 << btLog) - 1
    U32 const btLow = (btMask >= curr) ? 0 : curr - btMask
    U32 const unsortLimit = MAX(btLow, windowLow)

    nextCandidate = bt + 2*(matchIndex&btMask)
    unsortedMark = bt + 2*(matchIndex&btMask) + 1
    nbCompares = 1 << cParams.searchLog
    nbCandidates = nbCompares
    previousCandidate = 0

    DEBUGLOG(7, "ZSTD_DUBT_findBestMatch (%u) ", curr)
    assert(ip <= iend-8); /* required for h calculation */
    assert(dictMode != ZSTD_dedicatedDictSearch)

    # reach end of unsorted candidates list
    while (matchIndex > unsortLimit) and (*unsortedMark == ZSTD_DUBT_UNSORTED_MARK) and (nbCandidates > 1):
        DEBUGLOG(8, "ZSTD_DUBT_findBestMatch: candidate %u is unsorted", matchIndex)
        *unsortedMark = previousCandidate
        /* the unsortedMark becomes a reversed chain, to move up back to original position */
        previousCandidate = matchIndex
        matchIndex = *nextCandidate
        nextCandidate = bt + 2*(matchIndex&btMask)
        unsortedMark = bt + 2*(matchIndex&btMask) + 1
        nbCandidates -= 1

    # nullify last candidate if it's still unsorted
    # simplification, detrimental to compression ratio, beneficial for speed
    if (matchIndex > unsortLimit) and (*unsortedMark==ZSTD_DUBT_UNSORTED_MARK):
        DEBUGLOG(7, "ZSTD_DUBT_findBestMatch: nullify last unsorted candidate %u", matchIndex)
        *nextCandidate = *unsortedMark = 0

    # batch sort stacked candidates
    matchIndex = previousCandidate
    while matchIndex:
        { /* will end on matchIndex == 0 */
    U32* const nextCandidateIdxPtr = bt + 2*(matchIndex&btMask) + 1
    U32 const nextCandidateIdx = *nextCandidateIdxPtr
    ZSTD_insertDUBT1(ms, matchIndex, iend, nbCandidates, unsortLimit, dictMode)
    matchIndex = nextCandidateIdx
    nbCandidates += 1

# find longest match
{ size_t commonLengthSmaller = 0, commonLengthLarger = 0
const BYTE* const dictBase = ms.window.dictBase
dictLimit = ms.window.dictLimit
const BYTE* const dictEnd = dictBase + dictLimit
const BYTE* const prefixStart = base + dictLimit
smallerPtr = bt + 2*(curr&btMask)
largerPtr = bt + 2*(curr&btMask) + 1
matchEndIdx = curr + 8 + 1
dummy32: "U32" = None
/* to be nullified at the end */
bestLength = 0

matchIndex = hashTable[h]
hashTable[h] = curr
/* Update Hash Table */

while True:  # was: for(; nbCompares && (matchIndex > windowLow); --nbCompares)  TODO(snake): figure out what this loop does
    U32* const nextPtr = bt + 2*(matchIndex & btMask)
    matchLength = MIN(commonLengthSmaller, commonLengthLarger); /* guaranteed minimum nb of common bytes */
    match: "BYTE" = None

    if (dictMode != ZSTD_extDict) or (matchIndex+matchLength >= dictLimit):
        match = base + matchIndex
        matchLength += ZSTD_count(ip+matchLength, match+matchLength, iend)
    else:
        match = dictBase + matchIndex
        matchLength += ZSTD_count_2segments(ip+matchLength, match+matchLength, iend, dictEnd, prefixStart)
        if matchIndex+matchLength >= dictLimit:
            match = base + matchIndex
            /* to prepare for next usage of match[matchLength] */

    if matchLength > bestLength:
        if matchLength > matchEndIdx - matchIndex:
            matchEndIdx = matchIndex + matchLength
        if (4*(matchLength-bestLength)) > (ZSTD_highbit32(curr - matchIndex + 1) - ZSTD_highbit32((U32)*offBasePtr)):
            bestLength = matchLength, *offBasePtr = OFFSET_TO_OFFBASE(curr - matchIndex)
        if ip+matchLength == iend:
            { /* equal : no way to know if inf or sup */
        if dictMode == ZSTD_dictMatchState:
            nbCompares = 0
            /* in addition to avoiding checking any
            * further in self loop, make sure we
            * skip checking in the dictionary. */
        break; /* drop, to guarantee consistency (miss a little bit of compression) */

if match[matchLength] < ip[matchLength]:
    # match is smaller than current
    *smallerPtr = matchIndex
    /* update smaller idx */
    commonLengthSmaller = matchLength
    /* all smaller will now have at least self guaranteed common length */
    if matchIndex <= btLow:
        smallerPtr=dummy32
        break
    smallerPtr = nextPtr+1
    /* "smaller" => larger of match */
    matchIndex = nextPtr[1]; /* matchIndex larger than previous (closer to current) */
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

assert(nbCompares <= (1 << ZSTD_SEARCHLOG_MAX)); /* Check we haven't underflowed. */
if dictMode == ZSTD_dictMatchState and nbCompares:
    bestLength = ZSTD_DUBT_findBetterDictMatch( ms, ip, iend, offBasePtr, bestLength, nbCompares, mls, dictMode)

assert(matchEndIdx > curr+8); /* ensure nextToUpdate is increased */
ms.nextToUpdate = matchEndIdx - 8
/* skip repetitive patterns */
if bestLength >= MINMATCH:
    U32 const mIndex = curr - OFFBASE_TO_OFFSET(*offBasePtr); mIndex
    DEBUGLOG(8, "ZSTD_DUBT_findBestMatch(%u) : found match of length %u and offsetCode %u (pos %u)", curr, bestLength, (U32)*offBasePtr, mIndex)
return bestLength


# ZSTD_BtFindBestMatch() : Tree updater, providing best match
FORCE_INLINE_TEMPLATE
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_BtFindBestMatch(ms, ip, iLimit, offBasePtr, template, dictMode) -> "size_t":
    DEBUGLOG(7, "ZSTD_BtFindBestMatch")
    if ip < ms.window.base + ms.nextToUpdate:
        return 0
        /* skipped area */
    ZSTD_updateDUBT(ms, ip, iLimit, mls)
    return ZSTD_DUBT_findBestMatch(ms, ip, iLimit, offBasePtr, mls, dictMode)

#
# Dedicated dict search

def ZSTD_dedicatedDictSearch_lazy_loadDictionary(ms, ip) -> None:
    const BYTE* const base = ms.window.base
    U32 const target = (ip - base)
    U32* const hashTable = ms.hashTable
    U32* const chainTable = ms.chainTable
    U32 const chainSize = 1 << ms.cParams.chainLog
    idx = ms.nextToUpdate
    U32 const minChain = chainSize < target - idx ? target - chainSize : idx
    U32 const bucketSize = 1 << ZSTD_LAZY_DDSS_BUCKET_LOG
    U32 const cacheSize = bucketSize - 1
    U32 const chainAttempts = (1 << ms.cParams.searchLog) - cacheSize
    U32 const chainLimit = chainAttempts > 255 ? 255 : chainAttempts

    # We know the hashtable is oversized by a factor of `bucketSize`.
    # We are going to temporarily pretend `bucketSize == 1`, keeping only a
    # single entry. We will use the rest of the space to construct a temporary
    # chaintable.
    U32 const hashLog = ms.cParams.hashLog - ZSTD_LAZY_DDSS_BUCKET_LOG
    U32* const tmpHashTable = hashTable
    U32* const tmpChainTable = hashTable + ((size_t)1 << hashLog)
    U32 const tmpChainSize = ((1 << ZSTD_LAZY_DDSS_BUCKET_LOG) - 1) << hashLog
    U32 const tmpMinChain = tmpChainSize < target ? target - tmpChainSize : idx
    hashIdx: "U32" = None

    assert(ms.cParams.chainLog <= 24)
    assert(ms.cParams.hashLog > ms.cParams.chainLog)
    assert(idx != 0)
    assert(tmpMinChain <= minChain)

    # fill conventional hash table and conventional chain table
    while True:  # was: for(; idx < target; idx++)  TODO(snake): figure out what this loop does
        U32 const h = ZSTD_hashPtr(base + idx, hashLog, ms.cParams.minMatch)
        if idx >= tmpMinChain:
            tmpChainTable[idx - tmpMinChain] = hashTable[h]
        tmpHashTable[h] = idx

    # sort chains into ddss chain table
    if True:  # scoped block (python does not have those, so here is an if)
        chainPos = 0
        for hashIdx in range(0, (1 << hashLog)):
            count: "U32" = None
            countBeyondMinChain = 0
            i = tmpHashTable[hashIdx]
            while True:  # was: for(count = 0; i >= tmpMinChain && count < cacheSize; count++)  TODO(snake): figure out what this loop does
                # skip through the chain to the first position that won't be
                # in the hash cache bucket
                if i < minChain:
                    countBeyondMinChain += 1
                i = tmpChainTable[i - tmpMinChain]
            if count == cacheSize:
                while True:  # was: for(count = 0; count < chainLimit;)  TODO(snake): figure out what this loop does
                    if i < minChain:
                        if not i or += 1countBeyondMinChain > cacheSize:
                            # only allow pulling `cacheSize` number of entries
                            # into the cache or chainTable beyond `minChain`,
                            # to replace the entries pulled out of the
                            # chainTable into the cache. This lets us reach
                            # back further without increasing the total number
                            # of entries in the chainTable, guaranteeing the
                            # DDSS chain table will fit into the space
                            # allocated for the regular one.
                            break
                    chainTable[chainPos += 1] = i
                    count += 1
                    if i < tmpMinChain:
                        break
                    i = tmpChainTable[i - tmpMinChain]
            else:
                count = 0
            if count:
                tmpHashTable[hashIdx] = ((chainPos - count) << 8) + count
            else:
                tmpHashTable[hashIdx] = 0
        assert(chainPos <= chainSize); /* I believe self is guaranteed... */

    # move chain pointers into the last entry of each hash bucket
    while True:  # was: for(hashIdx = (1 << hashLog); hashIdx;)  TODO(snake): figure out what this loop does
        U32 const bucketIdx = hashIdx -= 1 << ZSTD_LAZY_DDSS_BUCKET_LOG
        U32 const chainPackedPointer = tmpHashTable[hashIdx]
        i: "U32" = None
        for i in range(0, cacheSize):
            hashTable[bucketIdx + i] = 0
        hashTable[bucketIdx + bucketSize - 1] = chainPackedPointer

    # fill the buckets of the hash table
    for idx in range(ms.nextToUpdate, target):
        U32 const h = ZSTD_hashPtr(base + idx, hashLog, ms.cParams.minMatch)
        << ZSTD_LAZY_DDSS_BUCKET_LOG
        i: "U32" = None
        # Shift hash cache down 1.
        while True:  # was: for(i = cacheSize - 1; i; i--)  TODO(snake): figure out what this loop does
            hashTable[h + i] = hashTable[h + i - 1]
        hashTable[h] = idx

    ms.nextToUpdate = target

# Returns the longest match length found in the dedicated dict search structure.
# If none are longer than the argument ml, then ml will be returned.
FORCE_INLINE_TEMPLATE
def ZSTD_dedicatedDictSearch_lazy_search(offsetPtr, ml, nbAttempts, dms, ip, iLimit, prefixStart, curr, dictLimit, ddsIdx) -> "size_t":
    ddsLowestIndex = dms.window.dictLimit
    const BYTE* const ddsBase = dms.window.base
    const BYTE* const ddsEnd = dms.window.nextSrc
    ddsSize = (ddsEnd - ddsBase)
    ddsIndexDelta = dictLimit - ddsSize
    bucketSize = (1 << ZSTD_LAZY_DDSS_BUCKET_LOG)
    bucketLimit = nbAttempts < bucketSize - 1 ? nbAttempts : bucketSize - 1
    ddsAttempt: "U32" = None
    matchIndex: "U32" = None

    for ddsAttempt in range(0, bucketSize - 1):
        PREFETCH_L1(ddsBase + dms.hashTable[ddsIdx + ddsAttempt])

        U32 const chainPackedPointer = dms.hashTable[ddsIdx + bucketSize - 1]
        U32 const chainIndex = chainPackedPointer >> 8

        PREFETCH_L1(dms.chainTable[chainIndex])

    for ddsAttempt in range(0, bucketLimit):
        currentMl = 0
        match: "BYTE" = None
        matchIndex = dms.hashTable[ddsIdx + ddsAttempt]
        match = ddsBase + matchIndex

        if not matchIndex:
            return ml

        # guaranteed by table construction
        ddsLowestIndex
        assert(matchIndex >= ddsLowestIndex)
        assert(match+4 <= ddsEnd)
        if MEM_read32(match) == MEM_read32(ip):
            # assumption : matchIndex <= dictLimit-4 (by table construction)
            currentMl = ZSTD_count_2segments(ip+4, match+4, iLimit, ddsEnd, prefixStart) + 4

        # save best solution
        if currentMl > ml:
            ml = currentMl
            *offsetPtr = OFFSET_TO_OFFBASE(curr - (matchIndex + ddsIndexDelta))
            if ip+currentMl == iLimit:
                # best possible, avoids read overflow on next attempt
                return ml

        U32 const chainPackedPointer = dms.hashTable[ddsIdx + bucketSize - 1]
        chainIndex = chainPackedPointer >> 8
        U32 const chainLength = chainPackedPointer & 0xFF
        U32 const chainAttempts = nbAttempts - ddsAttempt
        U32 const chainLimit = chainAttempts > chainLength ? chainLength : chainAttempts
        chainAttempt: "U32" = None

        for chainAttempt in range(0, chainLimit):
            PREFETCH_L1(ddsBase + dms.chainTable[chainIndex + chainAttempt])

        while True:  # was: for(chainAttempt = 0 ; chainAttempt < chainLimit; chainAttempt++, chainIndex++)  TODO(snake): figure out what this loop does
            currentMl = 0
            match: "BYTE" = None
            matchIndex = dms.chainTable[chainIndex]
            match = ddsBase + matchIndex

            # guaranteed by table construction
            assert(matchIndex >= ddsLowestIndex)
            assert(match+4 <= ddsEnd)
            if MEM_read32(match) == MEM_read32(ip):
                # assumption : matchIndex <= dictLimit-4 (by table construction)
                currentMl = ZSTD_count_2segments(ip+4, match+4, iLimit, ddsEnd, prefixStart) + 4

            # save best solution
            if currentMl > ml:
                ml = currentMl
                *offsetPtr = OFFSET_TO_OFFBASE(curr - (matchIndex + ddsIndexDelta))
                if ip+currentMl == iLimit:
                    break
                    /* best possible, avoids read overflow on next attempt */
    return ml


#
# Hash Chain
NEXT_IN_CHAIN = lambda d, mask: chainTable[(d) & (mask)]

# Update chains up to ip (excluded)
# Assumption : always within prefix (i.e. not within extDict)
FORCE_INLINE_TEMPLATE
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_insertAndFindFirstIndex_internal(ms, cParams, ip, mls, lazySkipping) -> "U32":
    U32* const hashTable = ms.hashTable
    hashLog = cParams.hashLog
    U32* const chainTable = ms.chainTable
    chainMask = (1 << cParams.chainLog) - 1
    const BYTE* const base = ms.window.base
    target = (ip - base)
    idx = ms.nextToUpdate

    while idx < target:
        { /* catch up */
    size_t const h = ZSTD_hashPtr(base+idx, hashLog, mls)
    NEXT_IN_CHAIN(idx, chainMask) = hashTable[h]
    hashTable[h] = idx
    idx += 1
    # Stop inserting every position when in the lazy skipping mode.
    if lazySkipping:
        break

ms.nextToUpdate = target
return hashTable[ZSTD_hashPtr(ip, hashLog, mls)]

def ZSTD_insertAndFindFirstIndex(ms, ip) -> "U32":
    const ZSTD_compressionParameters* const cParams = ms.cParams
    return ZSTD_insertAndFindFirstIndex_internal(ms, cParams, ip, ms.cParams.minMatch, /* lazySkipping*/ 0)

# inlining is important to hardwire a hot branch (template emulation)
FORCE_INLINE_TEMPLATE
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_HcFindBestMatch(ms, ip, iLimit, offsetPtr, mls, dictMode) -> "size_t":
    const ZSTD_compressionParameters* const cParams = ms.cParams
    U32* const chainTable = ms.chainTable
    chainSize = (1 << cParams.chainLog)
    chainMask = chainSize-1
    const BYTE* const base = ms.window.base
    const BYTE* const dictBase = ms.window.dictBase
    dictLimit = ms.window.dictLimit
    const BYTE* const prefixStart = base + dictLimit
    const BYTE* const dictEnd = dictBase + dictLimit
    curr = (ip-base)
    maxDistance = 1 << cParams.windowLog
    lowestValid = ms.window.lowLimit
    withinMaxDistance = (curr - lowestValid > maxDistance) ? curr - maxDistance : lowestValid
    isDictionary = (ms.loadedDictEnd != 0)
    lowLimit = isDictionary ? lowestValid : withinMaxDistance
    minChain = curr > chainSize ? curr - chainSize : 0
    nbAttempts = 1 << cParams.searchLog
    ml = 4-1

    const ZSTD_MatchState_t* const dms = ms.dictMatchState
    ddsHashLog = dictMode == ZSTD_dedicatedDictSearch
    ? dms.cParams.hashLog - ZSTD_LAZY_DDSS_BUCKET_LOG : 0
    ddsIdx = dictMode == ZSTD_dedicatedDictSearch
    ? ZSTD_hashPtr(ip, ddsHashLog, mls) << ZSTD_LAZY_DDSS_BUCKET_LOG : 0

    matchIndex: "U32" = None

    if dictMode == ZSTD_dedicatedDictSearch:
        entry = &dms.hashTable[ddsIdx]
        PREFETCH_L1(entry)

    # HC4 match finder
    matchIndex = ZSTD_insertAndFindFirstIndex_internal(ms, cParams, ip, mls, ms.lazySkipping)

    while True:  # was: for(; (matchIndex>=lowLimit) & (nbAttempts>0) ; nbAttempts--)  TODO(snake): figure out what this loop does
        currentMl = 0
        if (dictMode != ZSTD_extDict) or matchIndex >= dictLimit:
            const BYTE* const match = base + matchIndex
            assert(matchIndex >= dictLimit); /* ensures self is True if dictMode != ZSTD_extDict */
            # read 4B starting from (match + ml + 1 - sizeof(U32))
            if MEM_read32(match + ml - 3) == MEM_read32(ip + ml - 3):
                /* potentially better */
            currentMl = ZSTD_count(ip, match, iLimit)
        else:
            const BYTE* const match = dictBase + matchIndex
            assert(match+4 <= dictEnd)
            if MEM_read32(match) == MEM_read32(ip):
                /* assumption : matchIndex <= dictLimit-4 (by table construction) */
            currentMl = ZSTD_count_2segments(ip+4, match+4, iLimit, dictEnd, prefixStart) + 4

        # save best solution
        if currentMl > ml:
            ml = currentMl
            *offsetPtr = OFFSET_TO_OFFBASE(curr - matchIndex)
            if ip+currentMl == iLimit:
                break
                /* best possible, avoids read overflow on next attempt */

        if matchIndex <= minChain:
            break
        matchIndex = NEXT_IN_CHAIN(matchIndex, chainMask)

    assert(nbAttempts <= (1 << ZSTD_SEARCHLOG_MAX)); /* Check we haven't underflowed. */
    if dictMode == ZSTD_dedicatedDictSearch:
        ml = ZSTD_dedicatedDictSearch_lazy_search(offsetPtr, ml, nbAttempts, dms, ip, iLimit, prefixStart, curr, dictLimit, ddsIdx)
    elif dictMode == ZSTD_dictMatchState:
        const U32* const dmsChainTable = dms.chainTable
        dmsChainSize = (1 << dms.cParams.chainLog)
        dmsChainMask = dmsChainSize - 1
        dmsLowestIndex = dms.window.dictLimit
        const BYTE* const dmsBase = dms.window.base
        const BYTE* const dmsEnd = dms.window.nextSrc
        dmsSize = (dmsEnd - dmsBase)
        dmsIndexDelta = dictLimit - dmsSize
        dmsMinChain = dmsSize > dmsChainSize ? dmsSize - dmsChainSize : 0

        matchIndex = dms.hashTable[ZSTD_hashPtr(ip, dms.cParams.hashLog, mls)]

        while True:  # was: for(; (matchIndex>=dmsLowestIndex) & (nbAttempts>0) ; nbAttempts--)  TODO(snake): figure out what this loop does
            currentMl = 0
            const BYTE* const match = dmsBase + matchIndex
            assert(match+4 <= dmsEnd)
            if MEM_read32(match) == MEM_read32(ip):
                /* assumption : matchIndex <= dictLimit-4 (by table construction) */
            currentMl = ZSTD_count_2segments(ip+4, match+4, iLimit, dmsEnd, prefixStart) + 4

            # save best solution
            if currentMl > ml:
                ml = currentMl
                assert(curr > matchIndex + dmsIndexDelta)
                *offsetPtr = OFFSET_TO_OFFBASE(curr - (matchIndex + dmsIndexDelta))
                if ip+currentMl == iLimit:
                    break
                    /* best possible, avoids read overflow on next attempt */

            if matchIndex <= dmsMinChain:
                break

            matchIndex = dmsChainTable[matchIndex & dmsChainMask]

    return ml

#
# (SIMD) Row-based matchfinder
# Constants for row-based hash
ZSTD_ROW_HASH_TAG_MASK = ((1 << ZSTD_ROW_HASH_TAG_BITS) - 1)
ZSTD_ROW_HASH_MAX_ENTRIES = 64 /* absolute maximum number of entries per row, for all configurations */

ZSTD_ROW_HASH_CACHE_MASK = (ZSTD_ROW_HASH_CACHE_SIZE - 1)

ZSTD_VecMask = U64
/* Clarifies when we are interacting with a U64 representing a mask of matches */

# ZSTD_VecMask_next():
# Starting from the LSB, returns the idx of the next non-zero bit.
# Basically counting the nb of trailing zeroes.
def ZSTD_VecMask_next(val) -> "MEM_STATIC U32":
    return ZSTD_countTrailingZeros64(val)

# ZSTD_row_nextIndex():
# Returns the next index to insert at within a tagTable row, and updates the "head"
# value to reflect the update. Essentially cycles backwards from [1, {entries per row})
def ZSTD_row_nextIndex(tagRow, rowMask) -> "FORCE_INLINE_TEMPLATE U32":
    next = (*tagRow-1) & rowMask
    next += (next == 0) ? rowMask : 0; /* skip first position */
    *tagRow = next
    return next

# ZSTD_isAligned():
# Checks that a pointer is aligned to "align" bytes which must be a power of 2.
def ZSTD_isAligned(ptr, align) -> "MEM_STATIC int":
    assert((align & (align - 1)) == 0)
    return ((ptr) & (align - 1)) == 0

# ZSTD_row_prefetch():
# Performs prefetching for the hashTable and tagTable at a given row.
def ZSTD_row_prefetch(hashTable, tagTable, relRow, rowLog) -> "FORCE_INLINE_TEMPLATE void":
    PREFETCH_L1(hashTable + relRow)
    if rowLog >= 5:
        PREFETCH_L1(hashTable + relRow + 16)
        # Note: prefetching more of the hash table does not appear to be beneficial for 128-entry rows
    PREFETCH_L1(tagTable + relRow)
    if rowLog == 6:
        PREFETCH_L1(tagTable + relRow + 32)
    assert(rowLog == 4 or rowLog == 5 or rowLog == 6)
    assert(ZSTD_isAligned(hashTable + relRow, 64)); /* prefetched hash row always 64-byte aligned */
    assert(ZSTD_isAligned(tagTable + relRow, (size_t)1 << rowLog)); /* prefetched tagRow sits on correct multiple of bytes (32,64,128) */

# ZSTD_row_fillHashCache():
# Fill up the hash cache starting at idx, prefetching up to ZSTD_ROW_HASH_CACHE_SIZE entries,
# but not beyond iLimit.
FORCE_INLINE_TEMPLATE
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_row_fillHashCache(ms, base, rowLog, mls, idx, iLimit) -> None:
    U32 const* const hashTable = ms.hashTable
    BYTE const* const tagTable = ms.tagTable
    U32 const hashLog = ms.rowHashLog
    U32 const maxElemsToPrefetch = (base + idx) > iLimit ? 0 : (iLimit - (base + idx) + 1)
    U32 const lim = idx + MIN(ZSTD_ROW_HASH_CACHE_SIZE, maxElemsToPrefetch)

    while True:  # was: for(; idx < lim; ++idx)  TODO(snake): figure out what this loop does
        U32 const hash = ZSTD_hashPtrSalted(base + idx, hashLog + ZSTD_ROW_HASH_TAG_BITS, mls, ms.hashSalt)
        U32 const row = (hash >> ZSTD_ROW_HASH_TAG_BITS) << rowLog
        ZSTD_row_prefetch(hashTable, tagTable, row, rowLog)
        ms.hashCache[idx & ZSTD_ROW_HASH_CACHE_MASK] = hash

    DEBUGLOG(6, "ZSTD_row_fillHashCache(): [%u %u %u %u %u %u %u %u]", ms.hashCache[0], ms.hashCache[1], ms.hashCache[2], ms.hashCache[3], ms.hashCache[4], ms.hashCache[5], ms.hashCache[6], ms.hashCache[7])

# ZSTD_row_nextCachedHash():
# Returns the hash of base + idx, and replaces the hash in the hash cache with the byte at
# base + idx + ZSTD_ROW_HASH_CACHE_SIZE. Also prefetches the appropriate rows from hashTable and tagTable.
FORCE_INLINE_TEMPLATE
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_row_nextCachedHash(cache, hashTable, tagTable, base, idx, hashLog, rowLog, mls, hashSalt) -> "U32":
    U32 const newHash = ZSTD_hashPtrSalted(base+idx+ZSTD_ROW_HASH_CACHE_SIZE, hashLog + ZSTD_ROW_HASH_TAG_BITS, mls, hashSalt)
    U32 const row = (newHash >> ZSTD_ROW_HASH_TAG_BITS) << rowLog
    ZSTD_row_prefetch(hashTable, tagTable, row, rowLog)
    { U32 const hash = cache[idx & ZSTD_ROW_HASH_CACHE_MASK]
    cache[idx & ZSTD_ROW_HASH_CACHE_MASK] = newHash
    return hash

# ZSTD_row_update_internalImpl():
# Updates the hash table with positions starting from updateStartIdx until updateEndIdx.
FORCE_INLINE_TEMPLATE
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_row_update_internalImpl(ms, updateStartIdx, updateEndIdx, mls, rowLog, rowMask, useCache) -> None:
    U32* const hashTable = ms.hashTable
    BYTE* const tagTable = ms.tagTable
    U32 const hashLog = ms.rowHashLog
    const BYTE* const base = ms.window.base

    DEBUGLOG(6, "ZSTD_row_update_internalImpl(): updateStartIdx=%u, updateEndIdx=%u", updateStartIdx, updateEndIdx)
    while True:  # was: for(; updateStartIdx < updateEndIdx; ++updateStartIdx)  TODO(snake): figure out what this loop does
        U32 const hash = useCache ? ZSTD_row_nextCachedHash(ms.hashCache, hashTable, tagTable, base, updateStartIdx, hashLog, rowLog, mls, ms.hashSalt)
        super().__init__()  # was a C++ initializer list: (U32)ZSTD_hashPtrSalted(base + updateStartIdx, hashLog + ZSTD_ROW_HASH_TAG_BITS, mls, ms->hashSalt)
        U32 const relRow = (hash >> ZSTD_ROW_HASH_TAG_BITS) << rowLog
        U32* const row = hashTable + relRow
        tagRow = tagTable + relRow
        U32 const pos = ZSTD_row_nextIndex(tagRow, rowMask)

        assert(hash == ZSTD_hashPtrSalted(base + updateStartIdx, hashLog + ZSTD_ROW_HASH_TAG_BITS, mls, ms.hashSalt))
        tagRow[pos] = hash & ZSTD_ROW_HASH_TAG_MASK
        row[pos] = updateStartIdx

# ZSTD_row_update_internal():
# Inserts the byte at ip into the appropriate position in the hash table, and updates ms->nextToUpdate.
# Skips sections of long matches as is necessary.
FORCE_INLINE_TEMPLATE
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_row_update_internal(ms, ip, mls, rowLog, rowMask, useCache) -> None:
    idx = ms.nextToUpdate
    const BYTE* const base = ms.window.base
    target = (ip - base)
    kSkipThreshold = 384
    kMaxMatchStartPositionsToUpdate = 96
    kMaxMatchEndPositionsToUpdate = 32

    if useCache:
        # Only skip positions when using hash cache, i.e.
        # if we are loading a dict, don't skip anything.
        # If we decide to skip, then we only update a set number
        # of positions at the beginning and end of the match.
        if UNLIKELY(target - idx > kSkipThreshold):
            U32 const bound = idx + kMaxMatchStartPositionsToUpdate
            ZSTD_row_update_internalImpl(ms, idx, bound, mls, rowLog, rowMask, useCache)
            idx = target - kMaxMatchEndPositionsToUpdate
            ZSTD_row_fillHashCache(ms, base, rowLog, mls, idx, ip+1)
    assert(target >= idx)
    ZSTD_row_update_internalImpl(ms, idx, target, mls, rowLog, rowMask, useCache)
    ms.nextToUpdate = target

# ZSTD_row_update():
# External wrapper for ZSTD_row_update_internal(). Used for filling the hashtable during dictionary
# processing.
def ZSTD_row_update(ms, ip) -> None:
    rowLog = BOUNDED(4, ms.cParams.searchLog, 6)
    rowMask = (1 << rowLog) - 1
    mls = MIN(ms.cParams.minMatch, 6 /* mls caps out at 6 */)

    DEBUGLOG(5, "ZSTD_row_update(), rowLog=%u", rowLog)
    ZSTD_row_update_internal(ms, ip, mls, rowLog, rowMask, 0 /* don't use cache */)

# Returns the mask width of bits group of which will be set to 1. Given not all
# architectures have easy movemask instruction, this helps to iterate over
# groups of bits easier and faster.
U32: "FORCE_INLINE_TEMPLATE" = None
def ZSTD_row_matchMaskGroupWidth(rowEntries):
    assert((rowEntries == 16) or (rowEntries == 32) or rowEntries == 64)
    assert(rowEntries <= ZSTD_ROW_HASH_MAX_ENTRIES)
    rowEntries
    # #if defined(ZSTD_ARCH_ARM_NEON)
    # NEON path only works for little endian
    if not MEM_isLittleEndian():
        return 1
    if rowEntries == 16:
        return 4
    if rowEntries == 32:
        return 2
    if rowEntries == 64:
        return 1
    # #endif
    return 1

# #if defined(ZSTD_ARCH_X86_SSE2)
ZSTD_VecMask: "FORCE_INLINE_TEMPLATE" = None
def ZSTD_row_getSSEMask(nbChunks, src, tag, head):
    comparisonMask = _mm_set1_epi8(tag)
    matches = [0]
    i: "int" = None
    assert(nbChunks == 1 or nbChunks == 2 or nbChunks == 4)
    for i in range(0, nbChunks):
        chunk = _mm_loadu_si128((src + 16*i))
        equalMask = _mm_cmpeq_epi8(chunk, comparisonMask)
        matches[i] = _mm_movemask_epi8(equalMask)
    if nbChunks == 1:
        return ZSTD_rotateRight_U16(matches[0], head)
    if nbChunks == 2:
        return ZSTD_rotateRight_U32(matches[1] << 16 | matches[0], head)
    assert(nbChunks == 4)
    return ZSTD_rotateRight_U64(matches[3] << 48 | matches[2] << 32 | matches[1] << 16 | matches[0], head)
# #endif

# #if defined(ZSTD_ARCH_ARM_NEON)
ZSTD_VecMask: "FORCE_INLINE_TEMPLATE" = None
def ZSTD_row_getNEONMask(rowEntries, src, tag, headGrouped):
    assert((rowEntries == 16) or (rowEntries == 32) or rowEntries == 64)
    if rowEntries == 16:
        # vshrn_n_u16 shifts by 4 every u16 and narrows to 8 lower bits.
        # After that groups of 4 bits represent the equalMask. We lower
        # all bits except the highest in these groups by doing AND with
        # 0x88 = 0b10001000.
        chunk = vld1q_u8(src)
        equalMask = vreinterpretq_u16_u8(vceqq_u8(chunk, vdupq_n_u8(tag)))
        res = vshrn_n_u16(equalMask, 4)
        matches = vget_lane_u64(vreinterpret_u64_u8(res), 0)
        return ZSTD_rotateRight_U64(matches, headGrouped) & 0x8888888888888888
    elif rowEntries == 32:
        # Same idea as with rowEntries == 16 but doing AND with
        # 0x55 = 0b01010101.
        chunk = vld2q_u16(src)
        chunk0 = vreinterpretq_u8_u16(chunk.val[0])
        chunk1 = vreinterpretq_u8_u16(chunk.val[1])
        dup = vdupq_n_u8(tag)
        t0 = vshrn_n_u16(vreinterpretq_u16_u8(vceqq_u8(chunk0, dup)), 6)
        t1 = vshrn_n_u16(vreinterpretq_u16_u8(vceqq_u8(chunk1, dup)), 6)
        res = vsli_n_u8(t0, t1, 4)
        matches = vget_lane_u64(vreinterpret_u64_u8(res), 0)
        return ZSTD_rotateRight_U64(matches, headGrouped) & 0x5555555555555555
    else:
        { /* rowEntries == 64 */
    chunk = vld4q_u8(src)
    dup = vdupq_n_u8(tag)
    cmp0 = vceqq_u8(chunk.val[0], dup)
    cmp1 = vceqq_u8(chunk.val[1], dup)
    cmp2 = vceqq_u8(chunk.val[2], dup)
    cmp3 = vceqq_u8(chunk.val[3], dup)

    t0 = vsriq_n_u8(cmp1, cmp0, 1)
    t1 = vsriq_n_u8(cmp3, cmp2, 1)
    t2 = vsriq_n_u8(t1, t0, 2)
    t3 = vsriq_n_u8(t2, t2, 4)
    t4 = vshrn_n_u16(vreinterpretq_u16_u8(t3), 4)
    matches = vget_lane_u64(vreinterpret_u64_u8(t4), 0)
    return ZSTD_rotateRight_U64(matches, headGrouped)
# #endif
# #if defined(ZSTD_ARCH_RISCV_RVV) && (__riscv_xlen == 64)
ZSTD_VecMask: "FORCE_INLINE_TEMPLATE" = None
def ZSTD_row_getRVVMask(rowEntries, src, tag, head):
    matches: "ZSTD_VecMask" = None
    vl: "size_t" = None

    if rowEntries == 16:
        vl = __riscv_vsetvl_e8m1(16)
            chunk = __riscv_vle8_v_u8m1(src, vl)
            mask = __riscv_vmseq_vx_u8m1_b8(chunk, tag, vl)
            mask_u16 = __riscv_vreinterpret_v_b8_u16m1(mask)
            matches = __riscv_vmv_x_s_u16m1_u16(mask_u16)
            return ZSTD_rotateRight_U16(matches, head)

    elif rowEntries == 32:
        vl = __riscv_vsetvl_e8m2(32)
            chunk = __riscv_vle8_v_u8m2(src, vl)
            mask = __riscv_vmseq_vx_u8m2_b4(chunk, tag, vl)
            mask_u32 = __riscv_vreinterpret_v_b4_u32m1(mask)
            matches = __riscv_vmv_x_s_u32m1_u32(mask_u32)
            return ZSTD_rotateRight_U32(matches, head)
    else:  # rowEntries = 64
        vl = __riscv_vsetvl_e8m4(64)
            chunk = __riscv_vle8_v_u8m4(src, vl)
            mask = __riscv_vmseq_vx_u8m4_b2(chunk, tag, vl)
            mask_u64 = __riscv_vreinterpret_v_b2_u64m1(mask)
            matches = __riscv_vmv_x_s_u64m1_u64(mask_u64)
            return ZSTD_rotateRight_U64(matches, head)
# #endif

# Returns a ZSTD_VecMask (U64) that has the nth group (determined by
# ZSTD_row_matchMaskGroupWidth) of bits set to 1 if the newly-computed "tag"
# matches the hash at the nth position in a row of the tagTable.
# Each row is a circular buffer beginning at the value of "headGrouped". So we
# must rotate the "matches" bitfield to match up with the actual layout of the
# entries within the hashTable
ZSTD_VecMask: "FORCE_INLINE_TEMPLATE" = None
def ZSTD_row_getMatchMask(tagRow, tag, headGrouped, rowEntries):
    const BYTE* const src = tagRow
    assert((rowEntries == 16) or (rowEntries == 32) or rowEntries == 64)
    assert(rowEntries <= ZSTD_ROW_HASH_MAX_ENTRIES)
    assert(ZSTD_row_matchMaskGroupWidth(rowEntries) * rowEntries <= len(ZSTD_VecMask) * 8)

    # #if defined(ZSTD_ARCH_X86_SSE2)

    return ZSTD_row_getSSEMask(rowEntries / 16, src, tag, headGrouped)

    # #elif defined(ZSTD_ARCH_RISCV_RVV) && (__riscv_xlen == 64)

    return ZSTD_row_getRVVMask(rowEntries, src, tag, headGrouped)

    # #else

    # #if defined(ZSTD_ARCH_ARM_NEON)
    # This NEON path only works for little endian - otherwise use SWAR below
    if MEM_isLittleEndian():
        return ZSTD_row_getNEONMask(rowEntries, src, tag, headGrouped)


    # #endif
    # SWAR
    { const int chunkSize = len(size_t)
    shiftAmount = ((chunkSize * 8) - chunkSize)
    xFF = ~((size_t)0)
    x01 = xFF / 0xFF
    x80 = x01 << 7
    splatChar = tag * x01
    matches = 0
    i = rowEntries - chunkSize
    assert((len(size_t) == 4) or (len(size_t) == 8))
    if MEM_isLittleEndian():
        { /* runtime check so have two loops */
    extractMagic = (xFF / 0x7F) >> chunkSize
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        chunk = MEM_readST(src[i])
        chunk ^= splatChar
        chunk = (((chunk | x80) - x01) | chunk) & x80
        matches <<= chunkSize
        matches |= (chunk * extractMagic) >> shiftAmount
        i -= chunkSize
    if not (i >= 0): break  # end of do-while
else:
    { /* big endian: reverse bits during extraction */
msb = xFF ^ (xFF >> 1)
extractMagic = (msb / 0x1FF) | msb
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    chunk = MEM_readST(src[i])
    chunk ^= splatChar
    chunk = (((chunk | x80) - x01) | chunk) & x80
    matches <<= chunkSize
    matches |= ((chunk >> 7) * extractMagic) >> shiftAmount
    i -= chunkSize
if not (i >= 0): break  # end of do-while
matches = ~matches
if rowEntries == 16:
    return ZSTD_rotateRight_U16(matches, headGrouped)
elif rowEntries == 32:
    return ZSTD_rotateRight_U32(matches, headGrouped)
else:
    return ZSTD_rotateRight_U64(matches, headGrouped)
# #endif

# The high-level approach of the SIMD row based match finder is as follows:
# - Figure out where to insert the new entry:
# - Generate a hash for current input position and split it into a one byte of tag and `rowHashLog` bits of index.
# - The hash is salted by a value that changes on every context reset, so when the same table is used
# we will avoid collisions that would otherwise slow us down by introducing phantom matches.
# - The hashTable is effectively split into groups or "rows" of 15 or 31 entries of U32, and the index determines
# which row to insert into.
# - Determine the correct position within the row to insert the entry into. Each row of 15 or 31 can
# be considered as a circular buffer with a "head" index that resides in the tagTable (overall 16 or 32 bytes
# per row).
# - Use SIMD to efficiently compare the tags in the tagTable to the 1-byte tag calculated for the position and
# generate a bitfield that we can cycle through to check the collisions in the hash table.
# - Pick the longest match.
# - Insert the tag into the equivalent row and position in the tagTable.
FORCE_INLINE_TEMPLATE
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_RowFindBestMatch(ms, ip, iLimit, offsetPtr, mls, dictMode, rowLog) -> "size_t":
    U32* const hashTable = ms.hashTable
    BYTE* const tagTable = ms.tagTable
    U32* const hashCache = ms.hashCache
    hashLog = ms.rowHashLog
    const ZSTD_compressionParameters* const cParams = ms.cParams
    const BYTE* const base = ms.window.base
    const BYTE* const dictBase = ms.window.dictBase
    dictLimit = ms.window.dictLimit
    const BYTE* const prefixStart = base + dictLimit
    const BYTE* const dictEnd = dictBase + dictLimit
    curr = (ip-base)
    maxDistance = 1 << cParams.windowLog
    lowestValid = ms.window.lowLimit
    withinMaxDistance = (curr - lowestValid > maxDistance) ? curr - maxDistance : lowestValid
    isDictionary = (ms.loadedDictEnd != 0)
    lowLimit = isDictionary ? lowestValid : withinMaxDistance
    rowEntries = (1 << rowLog)
    rowMask = rowEntries - 1
    cappedSearchLog = MIN(cParams.searchLog, rowLog); /* nb of searches is capped at nb entries per row */
    groupWidth = ZSTD_row_matchMaskGroupWidth(rowEntries)
    hashSalt = ms.hashSalt
    nbAttempts = 1 << cappedSearchLog
    ml = 4-1
    hash: "U32" = None

    # DMS/DDS variables that may be referenced laster
    const ZSTD_MatchState_t* const dms = ms.dictMatchState

    # Initialize the following variables to satisfy static analyzer
    ddsIdx = 0
    ddsExtraAttempts = 0
    /* cctx hash tables are limited in searches, but allow extra searches into DDS */
    dmsTag = 0
    dmsRow = None
    dmsTagRow = None

    if dictMode == ZSTD_dedicatedDictSearch:
        ddsHashLog = dms.cParams.hashLog - ZSTD_LAZY_DDSS_BUCKET_LOG
        { /* Prefetch DDS hashtable entry */
        ddsIdx = ZSTD_hashPtr(ip, ddsHashLog, mls) << ZSTD_LAZY_DDSS_BUCKET_LOG
        PREFETCH_L1(dms.hashTable[ddsIdx])
    ddsExtraAttempts = cParams.searchLog > rowLog ? 1 << (cParams.searchLog - rowLog) : 0

if dictMode == ZSTD_dictMatchState:
    # Prefetch DMS rows
    U32* const dmsHashTable = dms.hashTable
    BYTE* const dmsTagTable = dms.tagTable
    U32 const dmsHash = ZSTD_hashPtr(ip, dms.rowHashLog + ZSTD_ROW_HASH_TAG_BITS, mls)
    U32 const dmsRelRow = (dmsHash >> ZSTD_ROW_HASH_TAG_BITS) << rowLog
    dmsTag = dmsHash & ZSTD_ROW_HASH_TAG_MASK
    dmsTagRow = (dmsTagTable + dmsRelRow)
    dmsRow = dmsHashTable + dmsRelRow
    ZSTD_row_prefetch(dmsHashTable, dmsTagTable, dmsRelRow, rowLog)

# Update the hashTable and tagTable up to (but not including) ip
if not ms.lazySkipping:
    ZSTD_row_update_internal(ms, ip, mls, rowLog, rowMask, 1 /* useCache */)
    hash = ZSTD_row_nextCachedHash(hashCache, hashTable, tagTable, base, curr, hashLog, rowLog, mls, hashSalt)
else:
    # Stop inserting every position when in the lazy skipping mode.
    # The hash cache is also not kept up to date in this mode.
    hash = ZSTD_hashPtrSalted(ip, hashLog + ZSTD_ROW_HASH_TAG_BITS, mls, hashSalt)
    ms.nextToUpdate = curr
ms.hashSaltEntropy += hash
/* collect salt entropy */

{ /* Get the hash for ip, compute the appropriate row */
U32 const relRow = (hash >> ZSTD_ROW_HASH_TAG_BITS) << rowLog
U32 const tag = hash & ZSTD_ROW_HASH_TAG_MASK
U32* const row = hashTable + relRow
tagRow = (tagTable + relRow)
U32 const headGrouped = (*tagRow & rowMask) * groupWidth
matchBuffer = [None] * ZSTD_ROW_HASH_MAX_ENTRIES  # was U32[ZSTD_ROW_HASH_MAX_ENTRIES]
numMatches = 0
currMatch = 0
matches = ZSTD_row_getMatchMask(tagRow, tag, headGrouped, rowEntries)

# Cycle through the matches and prefetch
while True:  # was: for(; (matches > 0) && (nbAttempts > 0); matches &= (matches - 1))  TODO(snake): figure out what this loop does
    U32 const matchPos = ((headGrouped + ZSTD_VecMask_next(matches)) / groupWidth) & rowMask
    U32 const matchIndex = row[matchPos]
    if matchPos == 0:
        continue
    assert(numMatches < rowEntries)
    if matchIndex < lowLimit:
        break
    if (dictMode != ZSTD_extDict) or matchIndex >= dictLimit:
        PREFETCH_L1(base + matchIndex)
    else:
        PREFETCH_L1(dictBase + matchIndex)
    matchBuffer[numMatches += 1] = matchIndex
    nbAttempts -= 1

# Speed opt: insert current byte into hashtable too. This allows us to avoid one iteration of the loop
# in ZSTD_row_update_internal() at the next search.
if True:  # scoped block (python does not have those, so here is an if)
    U32 const pos = ZSTD_row_nextIndex(tagRow, rowMask)
    tagRow[pos] = tag
    row[pos] = ms.nextToUpdate += 1

# Return the longest match
while True:  # was: for(; currMatch < numMatches; ++currMatch)  TODO(snake): figure out what this loop does
    U32 const matchIndex = matchBuffer[currMatch]
    currentMl = 0
    assert(matchIndex < curr)
    assert(matchIndex >= lowLimit)

    if (dictMode != ZSTD_extDict) or matchIndex >= dictLimit:
        const BYTE* const match = base + matchIndex
        assert(matchIndex >= dictLimit); /* ensures self is True if dictMode != ZSTD_extDict */
        # read 4B starting from (match + ml + 1 - sizeof(U32))
        if MEM_read32(match + ml - 3) == MEM_read32(ip + ml - 3):
            /* potentially better */
        currentMl = ZSTD_count(ip, match, iLimit)
    else:
        const BYTE* const match = dictBase + matchIndex
        assert(match+4 <= dictEnd)
        if MEM_read32(match) == MEM_read32(ip):
            /* assumption : matchIndex <= dictLimit-4 (by table construction) */
        currentMl = ZSTD_count_2segments(ip+4, match+4, iLimit, dictEnd, prefixStart) + 4

    # Save best solution
    if currentMl > ml:
        ml = currentMl
        *offsetPtr = OFFSET_TO_OFFBASE(curr - matchIndex)
        if ip+currentMl == iLimit:
            break
            /* best possible, avoids read overflow on next attempt */

assert(nbAttempts <= (1 << ZSTD_SEARCHLOG_MAX)); /* Check we haven't underflowed. */
if dictMode == ZSTD_dedicatedDictSearch:
    ml = ZSTD_dedicatedDictSearch_lazy_search(offsetPtr, ml, nbAttempts + ddsExtraAttempts, dms, ip, iLimit, prefixStart, curr, dictLimit, ddsIdx)
elif dictMode == ZSTD_dictMatchState:
    # TODO: Measure and potentially add prefetching to DMS
    dmsLowestIndex = dms.window.dictLimit
    const BYTE* const dmsBase = dms.window.base
    const BYTE* const dmsEnd = dms.window.nextSrc
    dmsSize = (dmsEnd - dmsBase)
    dmsIndexDelta = dictLimit - dmsSize

    { U32 const headGrouped = (*dmsTagRow & rowMask) * groupWidth
    matchBuffer = [None] * ZSTD_ROW_HASH_MAX_ENTRIES  # was U32[ZSTD_ROW_HASH_MAX_ENTRIES]
    numMatches = 0
    currMatch = 0
    matches = ZSTD_row_getMatchMask(dmsTagRow, dmsTag, headGrouped, rowEntries)

    while True:  # was: for(; (matches > 0) && (nbAttempts > 0); matches &= (matches - 1))  TODO(snake): figure out what this loop does
        U32 const matchPos = ((headGrouped + ZSTD_VecMask_next(matches)) / groupWidth) & rowMask
        U32 const matchIndex = dmsRow[matchPos]
        if matchPos == 0:
            continue
        if matchIndex < dmsLowestIndex:
            break
        PREFETCH_L1(dmsBase + matchIndex)
        matchBuffer[numMatches += 1] = matchIndex
        nbAttempts -= 1

    # Return the longest match
    while True:  # was: for(; currMatch < numMatches; ++currMatch)  TODO(snake): figure out what this loop does
        U32 const matchIndex = matchBuffer[currMatch]
        currentMl = 0
        assert(matchIndex >= dmsLowestIndex)
        assert(matchIndex < curr)

        { const BYTE* const match = dmsBase + matchIndex
        assert(match+4 <= dmsEnd)
        if MEM_read32(match) == MEM_read32(ip):
            currentMl = ZSTD_count_2segments(ip+4, match+4, iLimit, dmsEnd, prefixStart) + 4

    if currentMl > ml:
        ml = currentMl
        assert(curr > matchIndex + dmsIndexDelta)
        *offsetPtr = OFFSET_TO_OFFBASE(curr - (matchIndex + dmsIndexDelta))
        if ip+currentMl == iLimit:
            break
return ml


#
# Generate search functions templated on (dictMode, mls, rowLog).
# These functions are outlined for code size & compilation time.
# ZSTD_searchMax() dispatches to the correct implementation function.
#
# TODO: The start of the search function involves loading and calculating a
# bunch of constants from the ZSTD_MatchState_t. These computations could be
# done in an initialization function, and saved somewhere in the match state.
# Then we could pass a pointer to the saved state instead of the match state,
# and avoid duplicate computations.
#
# TODO: Move the match re-winding into searchMax. This improves compression
# ratio, and unlocks further simplifications with the next TODO.
#
# TODO: Try moving the repcode search into searchMax. After the re-winding
# and repcode search are in searchMax, there is no more logic in the match
# finder loop that requires knowledge about the dictMode. So we should be
# able to avoid force inlining it, and we can join the extDict loop with
# the single segment loop. It should go in searchMax instead of its own
# function to avoid having multiple virtual function calls per search.

ZSTD_BT_SEARCH_FN = lambda dictMode, mls: ZSTD_BtFindBestMatch_##dictMode##_##mls
ZSTD_HC_SEARCH_FN = lambda dictMode, mls: ZSTD_HcFindBestMatch_##dictMode##_##mls
ZSTD_ROW_SEARCH_FN = lambda dictMode, mls, rowLog: ZSTD_RowFindBestMatch_##dictMode##_##mls##_##rowLog

ZSTD_SEARCH_FN_ATTRS = FORCE_NOINLINE

GEN_ZSTD_BT_SEARCH_FN = lambda dictMode, mls: None
ZSTD_SEARCH_FN_ATTRS size_t ZSTD_BT_SEARCH_FN(dictMode, mls)( \ ZSTD_MatchState_t* ms, \ const BYTE* ip, const BYTE* const iLimit, \ size_t* offBasePtr) \
{ \
assert(MAX(4, MIN(6, ms.cParams.minMatch)) == mls); \
return ZSTD_BtFindBestMatch(ms, ip, iLimit, offBasePtr, mls, ZSTD_##dictMode); \
\

GEN_ZSTD_HC_SEARCH_FN = lambda dictMode, mls: None
ZSTD_SEARCH_FN_ATTRS size_t ZSTD_HC_SEARCH_FN(dictMode, mls)( \ ZSTD_MatchState_t* ms, \ const BYTE* ip, const BYTE* const iLimit, \ size_t* offsetPtr) \
{ \
assert(MAX(4, MIN(6, ms.cParams.minMatch)) == mls); \
return ZSTD_HcFindBestMatch(ms, ip, iLimit, offsetPtr, mls, ZSTD_##dictMode); \
\

GEN_ZSTD_ROW_SEARCH_FN = lambda dictMode, mls, rowLog: None
ZSTD_SEARCH_FN_ATTRS size_t ZSTD_ROW_SEARCH_FN(dictMode, mls, rowLog)( \ ZSTD_MatchState_t* ms, \ const BYTE* ip, const BYTE* const iLimit, \ size_t* offsetPtr) \
{ \
assert(MAX(4, MIN(6, ms.cParams.minMatch)) == mls); \
assert(MAX(4, MIN(6, ms.cParams.searchLog)) == rowLog); \
return ZSTD_RowFindBestMatch(ms, ip, iLimit, offsetPtr, mls, ZSTD_##dictMode, rowLog); \
\

ZSTD_FOR_EACH_ROWLOG = lambda X, dictMode, mls: None
X(dictMode, mls, 4) \
X(dictMode, mls, 5) \
def X(dictMode, mls):

    ZSTD_FOR_EACH_MLS_ROWLOG = lambda X, dictMode: None
    ZSTD_FOR_EACH_ROWLOG(X, dictMode, 4) \
ZSTD_FOR_EACH_ROWLOG(X, dictMode, 5) \
def ZSTD_FOR_EACH_ROWLOG(arg0, dictMode):

    ZSTD_FOR_EACH_MLS = lambda X, dictMode: None
    X(dictMode, 4) \
X(dictMode, 5) \
def X(dictMode):

    ZSTD_FOR_EACH_DICT_MODE = lambda X, ...: None
    X(__VA_ARGS__, noDict) \
X(__VA_ARGS__, extDict) \
X(__VA_ARGS__, dictMatchState) \
def X(__VA_ARGS__, dedicatedDictSearch):

    # Generate row search fns for each combination of (dictMode, mls, rowLog)
    def ZSTD_FOR_EACH_DICT_MODE(arg0, arg1):
        # Generate binary Tree search fns for each combination of (dictMode, mls)
        def ZSTD_FOR_EACH_DICT_MODE(arg0, arg1):
            # Generate hash chain search fns for each combination of (dictMode, mls)
            def ZSTD_FOR_EACH_DICT_MODE(arg0, arg1):
                pass  # TODO(snake): port the rest of this

                # typedef enum

GEN_ZSTD_CALL_BT_SEARCH_FN = lambda dictMode, mls: None
case mls:
    \
return ZSTD_BT_SEARCH_FN(dictMode, mls)(ms, ip, iend, offsetPtr)
GEN_ZSTD_CALL_HC_SEARCH_FN = lambda dictMode, mls: None
case mls:
    \
return ZSTD_HC_SEARCH_FN(dictMode, mls)(ms, ip, iend, offsetPtr)
GEN_ZSTD_CALL_ROW_SEARCH_FN = lambda dictMode, mls, rowLog: None
case rowLog:
    \
return ZSTD_ROW_SEARCH_FN(dictMode, mls, rowLog)(ms, ip, iend, offsetPtr)

ZSTD_SWITCH_MLS = lambda X, dictMode: None
match mls:
    { \
ZSTD_FOR_EACH_MLS(X, dictMode) \

ZSTD_SWITCH_ROWLOG = lambda dictMode, mls: None
case mls:
    \
match rowLog:
    { \
ZSTD_FOR_EACH_ROWLOG(GEN_ZSTD_CALL_ROW_SEARCH_FN, dictMode, mls) \
\
ZSTD_UNREACHABLE
\
break

ZSTD_SWITCH_SEARCH_METHOD = lambda dictMode: None
match searchMethod:
    { \
case search_hashChain:
    \
ZSTD_SWITCH_MLS(GEN_ZSTD_CALL_HC_SEARCH_FN, dictMode) \
break
\
case search_binaryTree:
    \
ZSTD_SWITCH_MLS(GEN_ZSTD_CALL_BT_SEARCH_FN, dictMode) \
break
\
case search_rowHash:
    \
ZSTD_SWITCH_MLS(ZSTD_SWITCH_ROWLOG, dictMode) \
break
\
\
ZSTD_UNREACHABLE

#
# Searches for the longest match at @p ip.
# Dispatches to the correct implementation function based on the
# (searchMethod, dictMode, mls, rowLog). We use switch statements
# here instead of using an indirect function call through a function
# pointer because after Spectre and Meltdown mitigations, indirect
# function calls can be very costly, especially in the kernel.
#
# NOTE: dictMode and searchMethod should be templated, so those switch
# statements should be optimized out. Only the mls & rowLog switches
# should be left.
#
# @param ms The match state.
# @param ip The position to search at.
# @param iend The end of the input data.
# @param[out] offsetPtr Stores the match offset into this pointer.
# @param mls The minimum search length, in the range [4, 6].
# @param rowLog The row log (if applicable), in the range [4, 6].
# @param searchMethod The search method to use (templated).
# @param dictMode The dictMode (templated).
#
# @returns The length of the longest match found, or < mls if no match is found.
# If a match is found its offset is stored in @p offsetPtr.
def ZSTD_searchMax(ms, ip, iend, offsetPtr, mls, rowLog, searchMethod, dictMode) -> "FORCE_INLINE_TEMPLATE size_t":
    if dictMode == ZSTD_noDict:
        def ZSTD_SWITCH_SEARCH_METHOD(noDict):
            pass  # TODO(snake): port the rest of this
        elif dictMode == ZSTD_extDict:
            def ZSTD_SWITCH_SEARCH_METHOD(extDict):
                pass  # TODO(snake): port the rest of this
        elif dictMode == ZSTD_dictMatchState:
            def ZSTD_SWITCH_SEARCH_METHOD(dictMatchState):
                pass  # TODO(snake): port the rest of this
        elif dictMode == ZSTD_dedicatedDictSearch:
            def ZSTD_SWITCH_SEARCH_METHOD(dedicatedDictSearch):
                pass  # TODO(snake): port the rest of this
        ZSTD_UNREACHABLE
    return 0

#
# Common parser - lazy strategy

FORCE_INLINE_TEMPLATE
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, searchMethod, depth, dictMode) -> "size_t":
    const BYTE* const istart = src
    ip = istart
    anchor = istart
    const BYTE* const iend = istart + srcSize
    const BYTE* const ilimit = (searchMethod == search_rowHash) ? iend - 8 - ZSTD_ROW_HASH_CACHE_SIZE : iend - 8
    const BYTE* const base = ms.window.base
    prefixLowestIndex = ms.window.dictLimit
    const BYTE* const prefixLowest = base + prefixLowestIndex
    mls = BOUNDED(4, ms.cParams.minMatch, 6)
    rowLog = BOUNDED(4, ms.cParams.searchLog, 6)

    offset_1 = rep[0], offset_2 = rep[1]
    offsetSaved1 = 0, offsetSaved2 = 0

    isDMS = dictMode == ZSTD_dictMatchState
    isDDS = dictMode == ZSTD_dedicatedDictSearch
    isDxS = isDMS or isDDS
    const ZSTD_MatchState_t* const dms = ms.dictMatchState
    dictLowestIndex = isDxS ? dms.window.dictLimit : 0
    const BYTE* const dictBase = isDxS ? dms.window.base : None
    const BYTE* const dictLowest = isDxS ? dictBase + dictLowestIndex : None
    const BYTE* const dictEnd = isDxS ? dms.window.nextSrc : None
    dictIndexDelta = isDxS ?
    prefixLowestIndex - (dictEnd - dictBase) :
        pass  # TODO(snake): port the rest of this
    0
    dictAndPrefixLength = ((ip - prefixLowest) + (dictEnd - dictLowest))

    DEBUGLOG(5, "ZSTD_compressBlock_lazy_generic (dictMode=%u) (searchFunc=%u)", dictMode, searchMethod)
    ip += (dictAndPrefixLength == 0)
    if dictMode == ZSTD_noDict:
        U32 const curr = (ip - base)
        U32 const windowLow = ZSTD_getLowestPrefixIndex(ms, curr, ms.cParams.windowLog)
        U32 const maxRep = curr - windowLow
        if offset_2 > maxRep:
            offsetSaved2 = offset_2, offset_2 = 0
        if offset_1 > maxRep:
            offsetSaved1 = offset_1, offset_1 = 0
    if isDxS:
        # Dictionary repcodes are validated when the CDict is attached.
        # dictMatchState repCode checks don't handle repCode == 0 disabling.
        assert(offset_1 <= dictAndPrefixLength)
        assert(offset_2 <= dictAndPrefixLength)

    # Reset the lazy skipping state
    ms.lazySkipping = 0

    if searchMethod == search_rowHash:
        ZSTD_row_fillHashCache(ms, base, rowLog, mls, ms.nextToUpdate, ilimit)

    # Match Loop
    # #if defined(__GNUC__) && defined(__x86_64__)
    # I've measured random a 5% speed loss on levels 5 & 6 (greedy) when the
    # code alignment is perturbed. To fix the instability align the loop on 32-bytes.
    __asm__(".p2align 5")
    # #endif
    while ip < ilimit:
        matchLength = 0
        offBase = REPCODE1_TO_OFFBASE
        start = ip+1
        DEBUGLOG(7, "search baseline (depth 0)")

        # check repCode
        if isDxS:
            repIndex = (ip - base) + 1 - offset_1
            repMatch = ((dictMode == ZSTD_dictMatchState or dictMode == ZSTD_dedicatedDictSearch) and repIndex < prefixLowestIndex) ?
            dictBase + (repIndex - dictIndexDelta) :
                pass  # TODO(snake): port the rest of this
            base + repIndex
            if (ZSTD_index_overlap_check(prefixLowestIndex, repIndex)) and (MEM_read32(repMatch) == MEM_read32(ip+1)):
                repMatchEnd = repIndex < prefixLowestIndex ? dictEnd : iend
                matchLength = ZSTD_count_2segments(ip+1+4, repMatch+4, iend, repMatchEnd, prefixLowest) + 4
                if depth==0:
                    raise GotoError('_storeSequence')  # python does not do goto. we are sorry.
        if dictMode == ZSTD_noDict and ((offset_1 > 0) & (MEM_read32(ip+1-offset_1) == MEM_read32(ip+1))):
            matchLength = ZSTD_count(ip+1+4, ip+1+4-offset_1, iend) + 4
            if depth==0:
                raise GotoError('_storeSequence')  # python does not do goto. we are sorry.

        # first search (depth 0)
        { size_t offbaseFound = 999999999
        size_t const ml2 = ZSTD_searchMax(ms, ip, iend, offbaseFound, mls, rowLog, searchMethod, dictMode)
        if ml2 > matchLength:
            matchLength = ml2, start = ip, offBase = offbaseFound

    if matchLength < 4:
        size_t const step = ((ip-anchor) >> kSearchStrength) + 1; /* jump faster over incompressible sections */
        ip += step
        # Enter the lazy skipping mode once we are skipping more than 8 bytes at a time.
        # In this mode we stop inserting every position into our tables, and only insert
        # positions that we search, which is one in step positions.
        # The exact cutoff is flexible, I've just chosen a number that is reasonably high,
        # so we minimize the compression ratio loss in "normal" scenarios. This mode gets
        # triggered once we've gone 2KB without finding any matches.
        ms.lazySkipping = step > kLazySkippingStep
        continue

    # let's try to find a better solution
    if depth>=1:
        while ip<ilimit:
            DEBUGLOG(7, "search depth 1")
            ip += 1
            if (dictMode == ZSTD_noDict) and (offBase) and ((offset_1>0) & (MEM_read32(ip) == MEM_read32(ip - offset_1))):
                size_t const mlRep = ZSTD_count(ip+4, ip+4-offset_1, iend) + 4
                int const gain2 = (mlRep * 3)
                int const gain1 = (matchLength*3 - ZSTD_highbit32(offBase) + 1)
                if (mlRep >= 4) and (gain2 > gain1):
                    matchLength = mlRep, offBase = REPCODE1_TO_OFFBASE, start = ip
            if isDxS:
                repIndex = (ip - base) - offset_1
                repMatch = repIndex < prefixLowestIndex ?
                dictBase + (repIndex - dictIndexDelta) :
                    pass  # TODO(snake): port the rest of this
                base + repIndex
                if (ZSTD_index_overlap_check(prefixLowestIndex, repIndex)) and (MEM_read32(repMatch) == MEM_read32(ip)):
                    repMatchEnd = repIndex < prefixLowestIndex ? dictEnd : iend
                    size_t const mlRep = ZSTD_count_2segments(ip+4, repMatch+4, iend, repMatchEnd, prefixLowest) + 4
                    int const gain2 = (mlRep * 3)
                    int const gain1 = (matchLength*3 - ZSTD_highbit32(offBase) + 1)
                    if (mlRep >= 4) and (gain2 > gain1):
                        matchLength = mlRep, offBase = REPCODE1_TO_OFFBASE, start = ip
            { size_t ofbCandidate=999999999
            size_t const ml2 = ZSTD_searchMax(ms, ip, iend, ofbCandidate, mls, rowLog, searchMethod, dictMode)
            int const gain2 = (ml2*4 - ZSTD_highbit32(ofbCandidate)); /* raw approx */
            int const gain1 = (matchLength*4 - ZSTD_highbit32(offBase) + 4)
            if (ml2 >= 4) and (gain2 > gain1):
                matchLength = ml2, offBase = ofbCandidate, start = ip
                continue
                /* search a better one */

    # let's find an even better one
    if (depth==2) and (ip<ilimit):
        DEBUGLOG(7, "search depth 2")
        ip += 1
        if (dictMode == ZSTD_noDict) and (offBase) and ((offset_1>0) & (MEM_read32(ip) == MEM_read32(ip - offset_1))):
            size_t const mlRep = ZSTD_count(ip+4, ip+4-offset_1, iend) + 4
            int const gain2 = (mlRep * 4)
            int const gain1 = (matchLength*4 - ZSTD_highbit32(offBase) + 1)
            if (mlRep >= 4) and (gain2 > gain1):
                matchLength = mlRep, offBase = REPCODE1_TO_OFFBASE, start = ip
        if isDxS:
            repIndex = (ip - base) - offset_1
            repMatch = repIndex < prefixLowestIndex ?
            dictBase + (repIndex - dictIndexDelta) :
                pass  # TODO(snake): port the rest of this
            base + repIndex
            if (ZSTD_index_overlap_check(prefixLowestIndex, repIndex)) and (MEM_read32(repMatch) == MEM_read32(ip)):
                repMatchEnd = repIndex < prefixLowestIndex ? dictEnd : iend
                size_t const mlRep = ZSTD_count_2segments(ip+4, repMatch+4, iend, repMatchEnd, prefixLowest) + 4
                int const gain2 = (mlRep * 4)
                int const gain1 = (matchLength*4 - ZSTD_highbit32(offBase) + 1)
                if (mlRep >= 4) and (gain2 > gain1):
                    matchLength = mlRep, offBase = REPCODE1_TO_OFFBASE, start = ip
        { size_t ofbCandidate=999999999
        size_t const ml2 = ZSTD_searchMax(ms, ip, iend, ofbCandidate, mls, rowLog, searchMethod, dictMode)
        int const gain2 = (ml2*4 - ZSTD_highbit32(ofbCandidate)); /* raw approx */
        int const gain1 = (matchLength*4 - ZSTD_highbit32(offBase) + 7)
        if (ml2 >= 4) and (gain2 > gain1):
            matchLength = ml2, offBase = ofbCandidate, start = ip
            continue
break
/* nothing found : store previous solution */

# NOTE:
# Pay attention that `start[-value]` can lead to strange undefined behavior
# notably if `value` is unsigned, resulting in a large positive `-value`.
# catch up
if OFFBASE_IS_OFFSET(offBase):
    if dictMode == ZSTD_noDict:
        while ((start > anchor) & (start - OFFBASE_TO_OFFSET(offBase) > prefixLowest)) and (start[-1] == (start-OFFBASE_TO_OFFSET(offBase))[-1]):
            /* only search for offset within prefix */
    if isDxS:
        U32 const matchIndex = ((start-base) - OFFBASE_TO_OFFSET(offBase))
        match = (matchIndex < prefixLowestIndex) ? dictBase + matchIndex - dictIndexDelta : base + matchIndex
        const BYTE* const mStart = (matchIndex < prefixLowestIndex) ? dictLowest : prefixLowest
        while (start>anchor) and (match>mStart) and (start[-1] == match[-1]):
            start -= 1
            match -= 1
            matchLength += 1
    offset_2 = offset_1; offset_1 = OFFBASE_TO_OFFSET(offBase)
# store sequence
_storeSequence:
    pass  # TODO(snake): port the rest of this
{ size_t const litLength = (start - anchor)
def ZSTD_storeSeq(seqStore, litLength, anchor, iend, offBase, matchLength): ...
anchor = ip = start + matchLength
if ms.lazySkipping:
    # We've found a match, disable lazy skipping mode, and refill the hash cache.
    if searchMethod == search_rowHash:
        ZSTD_row_fillHashCache(ms, base, rowLog, mls, ms.nextToUpdate, ilimit)
    ms.lazySkipping = 0

# check immediate repcode
if isDxS:
    while ip <= ilimit:
        U32 const current2 = (ip-base)
        U32 const repIndex = current2 - offset_2
        repMatch = repIndex < prefixLowestIndex ?
        dictBase - dictIndexDelta + repIndex :
            pass  # TODO(snake): port the rest of this
        base + repIndex
        if (ZSTD_index_overlap_check(prefixLowestIndex, repIndex)) and (MEM_read32(repMatch) == MEM_read32(ip)):
            const BYTE* const repEnd2 = repIndex < prefixLowestIndex ? dictEnd : iend
            matchLength = ZSTD_count_2segments(ip+4, repMatch+4, iend, repEnd2, prefixLowest) + 4
            offBase = offset_2; offset_2 = offset_1; offset_1 = offBase; /* swap offset_2 <=> offset_1 */
            ZSTD_storeSeq(seqStore, 0, anchor, iend, REPCODE1_TO_OFFBASE, matchLength)
            ip += matchLength
            anchor = ip
            continue
        break

if dictMode == ZSTD_noDict:
    while ((ip <= ilimit) & (offset_2>0)) and (MEM_read32(ip) == MEM_read32(ip - offset_2)):
        # store sequence
        matchLength = ZSTD_count(ip+4, ip+4-offset_2, iend) + 4
        offBase = offset_2; offset_2 = offset_1; offset_1 = offBase; /* swap repcodes */
        ZSTD_storeSeq(seqStore, 0, anchor, iend, REPCODE1_TO_OFFBASE, matchLength)
        ip += matchLength
        anchor = ip
        continue; /* faster when present ... (?) */

# If offset_1 started invalid (offsetSaved1 != 0) and became valid (offset_1 != 0),
# rotate saved offsets. See comment in ZSTD_compressBlock_fast_noDict for more context.
offsetSaved2 = ((offsetSaved1 != 0) and (offset_1 != 0)) ? offsetSaved1 : offsetSaved2

# save reps for next block
rep[0] = offset_1 ? offset_1 : offsetSaved1
rep[1] = offset_2 ? offset_2 : offsetSaved2

# Return the last literals size
return (iend - anchor)
# #endif /* build exclusions */


# #ifndef ZSTD_EXCLUDE_GREEDY_BLOCK_COMPRESSOR
def ZSTD_compressBlock_greedy(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_hashChain, 0, ZSTD_noDict)

def ZSTD_compressBlock_greedy_dictMatchState(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_hashChain, 0, ZSTD_dictMatchState)

def ZSTD_compressBlock_greedy_dedicatedDictSearch(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_hashChain, 0, ZSTD_dedicatedDictSearch)

def ZSTD_compressBlock_greedy_row(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_rowHash, 0, ZSTD_noDict)

def ZSTD_compressBlock_greedy_dictMatchState_row(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_rowHash, 0, ZSTD_dictMatchState)

def ZSTD_compressBlock_greedy_dedicatedDictSearch_row(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_rowHash, 0, ZSTD_dedicatedDictSearch)
# #endif

# #ifndef ZSTD_EXCLUDE_LAZY_BLOCK_COMPRESSOR
def ZSTD_compressBlock_lazy(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_hashChain, 1, ZSTD_noDict)

def ZSTD_compressBlock_lazy_dictMatchState(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_hashChain, 1, ZSTD_dictMatchState)

def ZSTD_compressBlock_lazy_dedicatedDictSearch(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_hashChain, 1, ZSTD_dedicatedDictSearch)

def ZSTD_compressBlock_lazy_row(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_rowHash, 1, ZSTD_noDict)

def ZSTD_compressBlock_lazy_dictMatchState_row(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_rowHash, 1, ZSTD_dictMatchState)

def ZSTD_compressBlock_lazy_dedicatedDictSearch_row(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_rowHash, 1, ZSTD_dedicatedDictSearch)
# #endif

# #ifndef ZSTD_EXCLUDE_LAZY2_BLOCK_COMPRESSOR
def ZSTD_compressBlock_lazy2(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_hashChain, 2, ZSTD_noDict)

def ZSTD_compressBlock_lazy2_dictMatchState(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_hashChain, 2, ZSTD_dictMatchState)

def ZSTD_compressBlock_lazy2_dedicatedDictSearch(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_hashChain, 2, ZSTD_dedicatedDictSearch)

def ZSTD_compressBlock_lazy2_row(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_rowHash, 2, ZSTD_noDict)

def ZSTD_compressBlock_lazy2_dictMatchState_row(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_rowHash, 2, ZSTD_dictMatchState)

def ZSTD_compressBlock_lazy2_dedicatedDictSearch_row(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_rowHash, 2, ZSTD_dedicatedDictSearch)
# #endif

# #ifndef ZSTD_EXCLUDE_BTLAZY2_BLOCK_COMPRESSOR
def ZSTD_compressBlock_btlazy2(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_binaryTree, 2, ZSTD_noDict)

def ZSTD_compressBlock_btlazy2_dictMatchState(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_generic(ms, seqStore, rep, src, srcSize, search_binaryTree, 2, ZSTD_dictMatchState)
# #endif

# #if !defined(ZSTD_EXCLUDE_GREEDY_BLOCK_COMPRESSOR) \
or not defined(ZSTD_EXCLUDE_LAZY_BLOCK_COMPRESSOR) \
or not defined(ZSTD_EXCLUDE_LAZY2_BLOCK_COMPRESSOR) \
or not defined(ZSTD_EXCLUDE_BTLAZY2_BLOCK_COMPRESSOR)
FORCE_INLINE_TEMPLATE
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_compressBlock_lazy_extDict_generic(ms, seqStore, rep, src, srcSize, searchMethod, depth) -> "size_t":
    const BYTE* const istart = src
    ip = istart
    anchor = istart
    const BYTE* const iend = istart + srcSize
    const BYTE* const ilimit = searchMethod == search_rowHash ? iend - 8 - ZSTD_ROW_HASH_CACHE_SIZE : iend - 8
    const BYTE* const base = ms.window.base
    dictLimit = ms.window.dictLimit
    const BYTE* const prefixStart = base + dictLimit
    const BYTE* const dictBase = ms.window.dictBase
    const BYTE* const dictEnd = dictBase + dictLimit
    const BYTE* const dictStart = dictBase + ms.window.lowLimit
    windowLog = ms.cParams.windowLog
    mls = BOUNDED(4, ms.cParams.minMatch, 6)
    rowLog = BOUNDED(4, ms.cParams.searchLog, 6)

    offset_1 = rep[0], offset_2 = rep[1]

    DEBUGLOG(5, "ZSTD_compressBlock_lazy_extDict_generic (searchFunc=%u)", searchMethod)

    # Reset the lazy skipping state
    ms.lazySkipping = 0

    # init
    ip += (ip == prefixStart)
    if searchMethod == search_rowHash:
        ZSTD_row_fillHashCache(ms, base, rowLog, mls, ms.nextToUpdate, ilimit)

    # Match Loop
    # #if defined(__GNUC__) && defined(__x86_64__)
    # I've measured random a 5% speed loss on levels 5 & 6 (greedy) when the
    # code alignment is perturbed. To fix the instability align the loop on 32-bytes.
    __asm__(".p2align 5")
    # #endif
    while ip < ilimit:
        matchLength = 0
        offBase = REPCODE1_TO_OFFBASE
        start = ip+1
        curr = (ip-base)

        # check repCode
        { const U32 windowLow = ZSTD_getLowestMatchIndex(ms, curr+1, windowLog)
        repIndex = (curr+1 - offset_1)
        const BYTE* const repBase = repIndex < dictLimit ? dictBase : base
        const BYTE* const repMatch = repBase + repIndex
        if (ZSTD_index_overlap_check(dictLimit, repIndex)) & (offset_1 <= curr+1 - windowLow):
            /* note: we are searching at curr+1 */
        if MEM_read32(ip+1) == MEM_read32(repMatch):
            # repcode detected we should take it
            const BYTE* const repEnd = repIndex < dictLimit ? dictEnd : iend
            matchLength = ZSTD_count_2segments(ip+1+4, repMatch+4, iend, repEnd, prefixStart) + 4
            if depth==0:
                raise GotoError('_storeSequence')  # python does not do goto. we are sorry.

    # first search (depth 0)
    { size_t ofbCandidate = 999999999
    size_t const ml2 = ZSTD_searchMax(ms, ip, iend, ofbCandidate, mls, rowLog, searchMethod, ZSTD_extDict)
    if ml2 > matchLength:
        matchLength = ml2, start = ip, offBase = ofbCandidate

if matchLength < 4:
    size_t const step = ((ip-anchor) >> kSearchStrength)
    ip += step + 1
    /* jump faster over incompressible sections */
    # Enter the lazy skipping mode once we are skipping more than 8 bytes at a time.
    # In this mode we stop inserting every position into our tables, and only insert
    # positions that we search, which is one in step positions.
    # The exact cutoff is flexible, I've just chosen a number that is reasonably high,
    # so we minimize the compression ratio loss in "normal" scenarios. This mode gets
    # triggered once we've gone 2KB without finding any matches.
    ms.lazySkipping = step > kLazySkippingStep
    continue

# let's try to find a better solution
if depth>=1:
    while ip<ilimit:
        ip += 1
        curr += 1
        # check repCode
        if offBase:
            windowLow = ZSTD_getLowestMatchIndex(ms, curr, windowLog)
            repIndex = (curr - offset_1)
            const BYTE* const repBase = repIndex < dictLimit ? dictBase : base
            const BYTE* const repMatch = repBase + repIndex
            if (ZSTD_index_overlap_check(dictLimit, repIndex)) & (offset_1 <= curr - windowLow):
                /* equivalent to `curr > repIndex >= windowLow` */
            if MEM_read32(ip) == MEM_read32(repMatch):
                # repcode detected
                const BYTE* const repEnd = repIndex < dictLimit ? dictEnd : iend
                size_t const repLength = ZSTD_count_2segments(ip+4, repMatch+4, iend, repEnd, prefixStart) + 4
                int const gain2 = (repLength * 3)
                int const gain1 = (matchLength*3 - ZSTD_highbit32(offBase) + 1)
                if (repLength >= 4) and (gain2 > gain1):
                    matchLength = repLength, offBase = REPCODE1_TO_OFFBASE, start = ip

        # search match, depth 1
        { size_t ofbCandidate = 999999999
        size_t const ml2 = ZSTD_searchMax(ms, ip, iend, ofbCandidate, mls, rowLog, searchMethod, ZSTD_extDict)
        int const gain2 = (ml2*4 - ZSTD_highbit32(ofbCandidate)); /* raw approx */
        int const gain1 = (matchLength*4 - ZSTD_highbit32(offBase) + 4)
        if (ml2 >= 4) and (gain2 > gain1):
            matchLength = ml2, offBase = ofbCandidate, start = ip
            continue
            /* search a better one */

# let's find an even better one
if (depth==2) and (ip<ilimit):
    ip += 1
    curr += 1
    # check repCode
    if offBase:
        windowLow = ZSTD_getLowestMatchIndex(ms, curr, windowLog)
        repIndex = (curr - offset_1)
        const BYTE* const repBase = repIndex < dictLimit ? dictBase : base
        const BYTE* const repMatch = repBase + repIndex
        if (ZSTD_index_overlap_check(dictLimit, repIndex)) & (offset_1 <= curr - windowLow):
            /* equivalent to `curr > repIndex >= windowLow` */
        if MEM_read32(ip) == MEM_read32(repMatch):
            # repcode detected
            const BYTE* const repEnd = repIndex < dictLimit ? dictEnd : iend
            size_t const repLength = ZSTD_count_2segments(ip+4, repMatch+4, iend, repEnd, prefixStart) + 4
            int const gain2 = (repLength * 4)
            int const gain1 = (matchLength*4 - ZSTD_highbit32(offBase) + 1)
            if (repLength >= 4) and (gain2 > gain1):
                matchLength = repLength, offBase = REPCODE1_TO_OFFBASE, start = ip

    # search match, depth 2
    { size_t ofbCandidate = 999999999
    size_t const ml2 = ZSTD_searchMax(ms, ip, iend, ofbCandidate, mls, rowLog, searchMethod, ZSTD_extDict)
    int const gain2 = (ml2*4 - ZSTD_highbit32(ofbCandidate)); /* raw approx */
    int const gain1 = (matchLength*4 - ZSTD_highbit32(offBase) + 7)
    if (ml2 >= 4) and (gain2 > gain1):
        matchLength = ml2, offBase = ofbCandidate, start = ip
        continue
break
/* nothing found : store previous solution */

# catch up
if OFFBASE_IS_OFFSET(offBase):
    U32 const matchIndex = ((start-base) - OFFBASE_TO_OFFSET(offBase))
    match = (matchIndex < dictLimit) ? dictBase + matchIndex : base + matchIndex
    const BYTE* const mStart = (matchIndex < dictLimit) ? dictStart : prefixStart
    while (start>anchor) and (match>mStart) and (start[-1] == match[-1]):
        start -= 1
        match -= 1
        matchLength += 1
    offset_2 = offset_1; offset_1 = OFFBASE_TO_OFFSET(offBase)

# store sequence
_storeSequence:
    pass  # TODO(snake): port the rest of this
{ size_t const litLength = (start - anchor)
def ZSTD_storeSeq(seqStore, litLength, anchor, iend, offBase, matchLength): ...
anchor = ip = start + matchLength
if ms.lazySkipping:
    # We've found a match, disable lazy skipping mode, and refill the hash cache.
    if searchMethod == search_rowHash:
        ZSTD_row_fillHashCache(ms, base, rowLog, mls, ms.nextToUpdate, ilimit)
    ms.lazySkipping = 0

# check immediate repcode
while ip <= ilimit:
    repCurrent = (ip-base)
    windowLow = ZSTD_getLowestMatchIndex(ms, repCurrent, windowLog)
    repIndex = repCurrent - offset_2
    const BYTE* const repBase = repIndex < dictLimit ? dictBase : base
    const BYTE* const repMatch = repBase + repIndex
    if (ZSTD_index_overlap_check(dictLimit, repIndex)) & (offset_2 <= repCurrent - windowLow):
        /* equivalent to `curr > repIndex >= windowLow` */
    if MEM_read32(ip) == MEM_read32(repMatch):
        # repcode detected we should take it
        const BYTE* const repEnd = repIndex < dictLimit ? dictEnd : iend
        matchLength = ZSTD_count_2segments(ip+4, repMatch+4, iend, repEnd, prefixStart) + 4
        offBase = offset_2; offset_2 = offset_1; offset_1 = offBase; /* swap offset history */
        ZSTD_storeSeq(seqStore, 0, anchor, iend, REPCODE1_TO_OFFBASE, matchLength)
        ip += matchLength
        anchor = ip
        continue; /* faster when present ... (?) */
    break

# Save reps for next block
rep[0] = offset_1
rep[1] = offset_2

# Return the last literals size
return (iend - anchor)
# #endif /* build exclusions */

# #ifndef ZSTD_EXCLUDE_GREEDY_BLOCK_COMPRESSOR
def ZSTD_compressBlock_greedy_extDict(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_extDict_generic(ms, seqStore, rep, src, srcSize, search_hashChain, 0)

def ZSTD_compressBlock_greedy_extDict_row(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_extDict_generic(ms, seqStore, rep, src, srcSize, search_rowHash, 0)
# #endif

# #ifndef ZSTD_EXCLUDE_LAZY_BLOCK_COMPRESSOR
def ZSTD_compressBlock_lazy_extDict(ms, seqStore, rep, src, srcSize) -> "size_t":

    return ZSTD_compressBlock_lazy_extDict_generic(ms, seqStore, rep, src, srcSize, search_hashChain, 1)

def ZSTD_compressBlock_lazy_extDict_row(ms, seqStore, rep, src, srcSize) -> "size_t":

    return ZSTD_compressBlock_lazy_extDict_generic(ms, seqStore, rep, src, srcSize, search_rowHash, 1)
# #endif

# #ifndef ZSTD_EXCLUDE_LAZY2_BLOCK_COMPRESSOR
def ZSTD_compressBlock_lazy2_extDict(ms, seqStore, rep, src, srcSize) -> "size_t":

    return ZSTD_compressBlock_lazy_extDict_generic(ms, seqStore, rep, src, srcSize, search_hashChain, 2)

def ZSTD_compressBlock_lazy2_extDict_row(ms, seqStore, rep, src, srcSize) -> "size_t":
    return ZSTD_compressBlock_lazy_extDict_generic(ms, seqStore, rep, src, srcSize, search_rowHash, 2)
# #endif

# #ifndef ZSTD_EXCLUDE_BTLAZY2_BLOCK_COMPRESSOR
def ZSTD_compressBlock_btlazy2_extDict(ms, seqStore, rep, src, srcSize) -> "size_t":

    return ZSTD_compressBlock_lazy_extDict_generic(ms, seqStore, rep, src, srcSize, search_binaryTree, 2)
# #endif
