# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstd_double_fast.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstd_double_fast.c` (779 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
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
from zstd_double_fast import *  # noqa: F403 (it is fine)

# #ifndef ZSTD_EXCLUDE_DFAST_BLOCK_COMPRESSOR  (preprocessor? i barely know her)

static
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_fillDoubleHashTableForCDict(ms, end, dtlm) -> None:
    const ZSTD_compressionParameters* const cParams = ms.cParams
    U32* const hashLarge = ms.hashTable
    U32 const hBitsL = cParams.hashLog + ZSTD_SHORT_CACHE_TAG_BITS
    U32 const mls = cParams.minMatch
    U32* const hashSmall = ms.chainTable
    U32 const hBitsS = cParams.chainLog + ZSTD_SHORT_CACHE_TAG_BITS
    const BYTE* const base = ms.window.base
    ip = base + ms.nextToUpdate
    const BYTE* const iend = (end) - HASH_READ_SIZE
    fastHashFillStep = 3

    # Always insert every fastHashFillStep position into the hash tables.
    # Insert the other positions into the large hash table if their entry
    # is empty.
    while True:  # was: for(; ip + fastHashFillStep - 1 <= iend; ip += fastHashFillStep)  TODO(snake): figure out what this loop does
        U32 const curr = (ip - base)
        i: "U32" = None
        for i in range(0, fastHashFillStep):
            size_t const smHashAndTag = ZSTD_hashPtr(ip + i, hBitsS, mls)
            size_t const lgHashAndTag = ZSTD_hashPtr(ip + i, hBitsL, 8)
            if i == 0:
                ZSTD_writeTaggedIndex(hashSmall, smHashAndTag, curr + i)
            if i == 0 or hashLarge[lgHashAndTag >> ZSTD_SHORT_CACHE_TAG_BITS] == 0:
                ZSTD_writeTaggedIndex(hashLarge, lgHashAndTag, curr + i)
            # Only load extra positions for ZSTD_dtlm_full
            if dtlm == ZSTD_dtlm_fast:
                break

static
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_fillDoubleHashTableForCCtx(ms, end, dtlm) -> None:
    const ZSTD_compressionParameters* const cParams = ms.cParams
    U32* const hashLarge = ms.hashTable
    U32 const hBitsL = cParams.hashLog
    U32 const mls = cParams.minMatch
    U32* const hashSmall = ms.chainTable
    U32 const hBitsS = cParams.chainLog
    const BYTE* const base = ms.window.base
    ip = base + ms.nextToUpdate
    const BYTE* const iend = (end) - HASH_READ_SIZE
    fastHashFillStep = 3

    # Always insert every fastHashFillStep position into the hash tables.
    # Insert the other positions into the large hash table if their entry
    # is empty.
    while True:  # was: for(; ip + fastHashFillStep - 1 <= iend; ip += fastHashFillStep)  TODO(snake): figure out what this loop does
        U32 const curr = (ip - base)
        i: "U32" = None
        for i in range(0, fastHashFillStep):
            size_t const smHash = ZSTD_hashPtr(ip + i, hBitsS, mls)
            size_t const lgHash = ZSTD_hashPtr(ip + i, hBitsL, 8)
            if i == 0:
                hashSmall[smHash] = curr + i
            if i == 0 or hashLarge[lgHash] == 0:
                hashLarge[lgHash] = curr + i
            # Only load extra positions for ZSTD_dtlm_full
            if dtlm == ZSTD_dtlm_fast:
                break

def ZSTD_fillDoubleHashTable(ms, end, dtlm, tfp) -> None:
    if tfp == ZSTD_tfp_forCDict:
        ZSTD_fillDoubleHashTableForCDict(ms, end, dtlm)
    else:
        ZSTD_fillDoubleHashTableForCCtx(ms, end, dtlm)


FORCE_INLINE_TEMPLATE
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_compressBlock_doubleFast_noDict_generic(ms, seqStore, rep, src, srcSize, template) -> "size_t":
    ZSTD_compressionParameters const* cParams = ms.cParams
    U32* const hashLong = ms.hashTable
    hBitsL = cParams.hashLog
    U32* const hashSmall = ms.chainTable
    hBitsS = cParams.chainLog
    const BYTE* const base = ms.window.base
    const BYTE* const istart = src
    anchor = istart
    endIndex = ((istart - base) + srcSize)
    # presumes that, if there is a dictionary, it must be using Attach mode
    prefixLowestIndex = ZSTD_getLowestPrefixIndex(ms, endIndex, cParams.windowLog)
    const BYTE* const prefixLowest = base + prefixLowestIndex
    const BYTE* const iend = istart + srcSize
    const BYTE* const ilimit = iend - HASH_READ_SIZE
    offset_1 = rep[0], offset_2=rep[1]
    offsetSaved1 = 0, offsetSaved2 = 0

    mLength: "size_t" = None
    offset: "U32" = None
    curr: "U32" = None

    # how many positions to search before increasing step size
    kStepIncr = 1 << kSearchStrength
    # the position at which to increment the step size if no match is found
    nextStep: "BYTE" = None
    step: "size_t" = None
    /* the current step size */

    hl0: "size_t" = None
    /* the long hash at ip */
    hl1: "size_t" = None
    /* the long hash at ip1 */

    idxl0: "U32" = None
    /* the long match index for ip */
    idxl1: "U32" = None
    /* the long match index for ip1 */

    matchl0: "BYTE" = None
    /* the long match for ip */
    matchs0: "BYTE" = None
    /* the short match for ip */
    matchl1: "BYTE" = None
    /* the long match for ip1 */
    matchs0_safe: "BYTE" = None
    /* matchs0 or safe address */

    ip = istart
    /* the current position */
    ip1: "BYTE" = None
    /* the next position */
    # Array of ~random data, should have low probability of matching data
    # we load from here instead of from tables, if matchl0/matchl1 are
    # invalid indices. Used to avoid unpredictable branches.
    dummy = [0x12,0x34,0x56,0x78,0x9a,0xbc,0xde,0xf0,0xe2,0xb4]

    DEBUGLOG(5, "ZSTD_compressBlock_doubleFast_noDict_generic")

    # init
    ip += ((ip - prefixLowest) == 0)
        U32 const current = (ip - base)
        U32 const windowLow = ZSTD_getLowestPrefixIndex(ms, current, cParams.windowLog)
        U32 const maxRep = current - windowLow
        if offset_2 > maxRep:
            offsetSaved2 = offset_2, offset_2 = 0
        if offset_1 > maxRep:
            offsetSaved1 = offset_1, offset_1 = 0

    # Outer Loop: one iteration per match found and stored
    while 1:
        step = 1
        nextStep = ip + kStepIncr
        ip1 = ip + step

        if ip1 > ilimit:
            raise GotoError('_cleanup')  # python does not do goto. we are sorry.

        hl0 = ZSTD_hashPtr(ip, hBitsL, 8)
        idxl0 = hashLong[hl0]
        matchl0 = base + idxl0

        # Inner Loop: one iteration per search / position
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            hs0 = ZSTD_hashPtr(ip, hBitsS, mls)
            idxs0 = hashSmall[hs0]
            curr = (ip-base)
            matchs0 = base + idxs0

            hashLong[hl0] = hashSmall[hs0] = curr
            /* update hash tables */

            # check noDict repcode
            if (offset_1 > 0) & (MEM_read32(ip+1-offset_1) == MEM_read32(ip+1)):
                mLength = ZSTD_count(ip+1+4, ip+1+4-offset_1, iend) + 4
                ip += 1
                ZSTD_storeSeq(seqStore, (ip-anchor), anchor, iend, REPCODE1_TO_OFFBASE, mLength)
                raise GotoError('_match_stored')  # python does not do goto. we are sorry.

            hl1 = ZSTD_hashPtr(ip1, hBitsL, 8)

            # idxl0 > prefixLowestIndex is a (somewhat) unpredictable branch.
            # However expression below complies into conditional move. Since
            # match is unlikely and we only *branch* on idxl0 > prefixLowestIndex
            # if there is a match, all branches become predictable.
            { const BYTE* const matchl0_safe = ZSTD_selectAddr(idxl0, prefixLowestIndex, matchl0, dummy[0])

            # check prefix long match
            if MEM_read64(matchl0_safe) == MEM_read64(ip) and matchl0_safe == matchl0:
                mLength = ZSTD_count(ip+8, matchl0+8, iend) + 8
                offset = (ip-matchl0)
                while ((ip>anchor) & (matchl0>prefixLowest)) and (ip[-1] == matchl0[-1]):
                    ip -= 1
                    matchl0 -= 1
                    mLength += 1
                raise GotoError('_match_found')  # python does not do goto. we are sorry.

        idxl1 = hashLong[hl1]
        matchl1 = base + idxl1

        # Same optimization as matchl0 above
        matchs0_safe = ZSTD_selectAddr(idxs0, prefixLowestIndex, matchs0, dummy[0])

        # check prefix short match
        if MEM_read32(matchs0_safe) == MEM_read32(ip) and matchs0_safe == matchs0:
            raise GotoError('_search_next_long')  # python does not do goto. we are sorry.

        if ip1 >= nextStep:
            PREFETCH_L1(ip1 + 64)
            PREFETCH_L1(ip1 + 128)
            step += 1
            nextStep += kStepIncr
        ip = ip1
        ip1 += step

        hl0 = hl1
        idxl0 = idxl1
        matchl0 = matchl1
        # #if defined(__aarch64__)
        PREFETCH_L1(ip+256)
        # #endif
    if not (ip1 <= ilimit): break  # end of do-while

    _cleanup:
        pass  # TODO(snake): port the rest of this
    # If offset_1 started invalid (offsetSaved1 != 0) and became valid (offset_1 != 0),
    # rotate saved offsets. See comment in ZSTD_compressBlock_fast_noDict for more context.
    offsetSaved2 = ((offsetSaved1 != 0) and (offset_1 != 0)) ? offsetSaved1 : offsetSaved2

    # save reps for next block
    rep[0] = offset_1 ? offset_1 : offsetSaved1
    rep[1] = offset_2 ? offset_2 : offsetSaved2

    # Return the last literals size
    return (iend - anchor)

    _search_next_long:
        pass  # TODO(snake): port the rest of this

    # short match found: let's check for a longer one
    mLength = ZSTD_count(ip+4, matchs0+4, iend) + 4
    offset = (ip - matchs0)

    # check long match at +1 position
    if (idxl1 > prefixLowestIndex) and (MEM_read64(matchl1) == MEM_read64(ip1)):
        size_t const l1len = ZSTD_count(ip1+8, matchl1+8, iend) + 8
        if l1len > mLength:
            # use the long match instead
            ip = ip1
            mLength = l1len
            offset = (ip-matchl1)
            matchs0 = matchl1

    while ((ip>anchor) & (matchs0>prefixLowest)) and (ip[-1] == matchs0[-1]):
        ip -= 1
        matchs0 -= 1
        mLength += 1

    # fall-through

    _match_found: /* requires ip, offset, mLength */
    offset_2 = offset_1
    offset_1 = offset

    if step < 4:
        # It is unsafe to write this value back to the hashtable when ip1 is
        # greater than or equal to the new ip we will have after we're done
        # processing this match. Rather than perform that test directly
        # (ip1 >= ip + mLength), which costs speed in practice, we do a simpler
        # more predictable test. The minmatch even if we take a short match is
        # 4 bytes, so as long as step, the distance between ip and ip1
        # (initially) is less than 4, we know ip1 < new ip.
        hashLong[hl1] = (ip1 - base)

    ZSTD_storeSeq(seqStore, (ip-anchor), anchor, iend, OFFSET_TO_OFFBASE(offset), mLength)

    _match_stored:
        pass  # TODO(snake): port the rest of this
    # match found
    ip += mLength
    anchor = ip

    if ip <= ilimit:
        # Complementary insertion
        # done after iLimit test, as candidates could be > iend-8
        { U32 const indexToInsert = curr+2
        hashLong[ZSTD_hashPtr(base+indexToInsert, hBitsL, 8)] = indexToInsert
        hashLong[ZSTD_hashPtr(ip-2, hBitsL, 8)] = (ip-2-base)
        hashSmall[ZSTD_hashPtr(base+indexToInsert, hBitsS, mls)] = indexToInsert
        hashSmall[ZSTD_hashPtr(ip-1, hBitsS, mls)] = (ip-1-base)

    # check immediate repcode
    while (ip <= ilimit) and ( (offset_2>0) & (MEM_read32(ip) == MEM_read32(ip - offset_2)) ):
        # store sequence
        size_t const rLength = ZSTD_count(ip+4, ip+4-offset_2, iend) + 4
        U32 const tmpOff = offset_2
        offset_2 = offset_1
        offset_1 = tmpOff
        /* swap offset_2 <=> offset_1 */
        hashSmall[ZSTD_hashPtr(ip, hBitsS, mls)] = (ip-base)
        hashLong[ZSTD_hashPtr(ip, hBitsL, 8)] = (ip-base)
        ZSTD_storeSeq(seqStore, 0, anchor, iend, REPCODE1_TO_OFFBASE, rLength)
        ip += rLength
        anchor = ip
        continue; /* faster when present ... (?) */


FORCE_INLINE_TEMPLATE
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_compressBlock_doubleFast_dictMatchState_generic(ms, seqStore, rep, src, srcSize, template) -> "size_t":
    ZSTD_compressionParameters const* cParams = ms.cParams
    U32* const hashLong = ms.hashTable
    hBitsL = cParams.hashLog
    U32* const hashSmall = ms.chainTable
    hBitsS = cParams.chainLog
    const BYTE* const base = ms.window.base
    const BYTE* const istart = src
    ip = istart
    anchor = istart
    endIndex = ((istart - base) + srcSize)
    # presumes that, if there is a dictionary, it must be using Attach mode
    prefixLowestIndex = ZSTD_getLowestPrefixIndex(ms, endIndex, cParams.windowLog)
    const BYTE* const prefixLowest = base + prefixLowestIndex
    const BYTE* const iend = istart + srcSize
    const BYTE* const ilimit = iend - HASH_READ_SIZE
    offset_1 = rep[0], offset_2=rep[1]

    const ZSTD_MatchState_t* const dms = ms.dictMatchState
    const ZSTD_compressionParameters* const dictCParams = dms.cParams
    const U32* const dictHashLong = dms.hashTable
    const U32* const dictHashSmall = dms.chainTable
    dictStartIndex = dms.window.dictLimit
    const BYTE* const dictBase = dms.window.base
    const BYTE* const dictStart = dictBase + dictStartIndex
    const BYTE* const dictEnd = dms.window.nextSrc
    dictIndexDelta = prefixLowestIndex - (dictEnd - dictBase)
    dictHBitsL = dictCParams.hashLog + ZSTD_SHORT_CACHE_TAG_BITS
    dictHBitsS = dictCParams.chainLog + ZSTD_SHORT_CACHE_TAG_BITS
    dictAndPrefixLength = ((ip - prefixLowest) + (dictEnd - dictStart))

    DEBUGLOG(5, "ZSTD_compressBlock_doubleFast_dictMatchState_generic")

    # if a dictionary is attached, it must be within window range
    assert(ms.window.dictLimit + (1 << cParams.windowLog) >= endIndex)

    if ms.prefetchCDictTables:
        size_t const hashTableBytes = (((size_t)1) << dictCParams.hashLog) * len(U32)
        size_t const chainTableBytes = (((size_t)1) << dictCParams.chainLog) * len(U32)
        PREFETCH_AREA(dictHashLong, hashTableBytes)
        PREFETCH_AREA(dictHashSmall, chainTableBytes)

    # init
    ip += (dictAndPrefixLength == 0)

    # Dictionary repcodes are validated when the CDict is attached.
    # dictMatchState repCode checks don't handle repCode == 0 disabling.
    assert(offset_1 <= dictAndPrefixLength)
    assert(offset_2 <= dictAndPrefixLength)

    # Main Search Loop
    while ip < ilimit:
        { /* < instead of <=, because repcode check at (ip+1) */
    mLength: "size_t" = None
    offset: "U32" = None
    size_t const h2 = ZSTD_hashPtr(ip, hBitsL, 8)
    size_t const h = ZSTD_hashPtr(ip, hBitsS, mls)
    size_t const dictHashAndTagL = ZSTD_hashPtr(ip, dictHBitsL, 8)
    size_t const dictHashAndTagS = ZSTD_hashPtr(ip, dictHBitsS, mls)
    U32 const dictMatchIndexAndTagL = dictHashLong[dictHashAndTagL >> ZSTD_SHORT_CACHE_TAG_BITS]
    U32 const dictMatchIndexAndTagS = dictHashSmall[dictHashAndTagS >> ZSTD_SHORT_CACHE_TAG_BITS]
    int const dictTagsMatchL = ZSTD_comparePackedTags(dictMatchIndexAndTagL, dictHashAndTagL)
    int const dictTagsMatchS = ZSTD_comparePackedTags(dictMatchIndexAndTagS, dictHashAndTagS)
    U32 const curr = (ip-base)
    U32 const matchIndexL = hashLong[h2]
    matchIndexS = hashSmall[h]
    matchLong = base + matchIndexL
    match = base + matchIndexS
    repIndex = curr + 1 - offset_1
    repMatch = (repIndex < prefixLowestIndex) ?
    dictBase + (repIndex - dictIndexDelta) :
        pass  # TODO(snake): port the rest of this
    base + repIndex
    hashLong[h2] = hashSmall[h] = curr
    /* update hash tables */

    # check repcode
    if (ZSTD_index_overlap_check(prefixLowestIndex, repIndex)) and (MEM_read32(repMatch) == MEM_read32(ip+1)):
        repMatchEnd = repIndex < prefixLowestIndex ? dictEnd : iend
        mLength = ZSTD_count_2segments(ip+1+4, repMatch+4, iend, repMatchEnd, prefixLowest) + 4
        ip += 1
        ZSTD_storeSeq(seqStore, (ip-anchor), anchor, iend, REPCODE1_TO_OFFBASE, mLength)
        raise GotoError('_match_stored')  # python does not do goto. we are sorry.

    if (matchIndexL >= prefixLowestIndex) and (MEM_read64(matchLong) == MEM_read64(ip)):
        # check prefix long match
        mLength = ZSTD_count(ip+8, matchLong+8, iend) + 8
        offset = (ip-matchLong)
        while ((ip>anchor) & (matchLong>prefixLowest)) and (ip[-1] == matchLong[-1]):
            ip -= 1
            matchLong -= 1
            mLength += 1
        raise GotoError('_match_found')  # python does not do goto. we are sorry.
    elif dictTagsMatchL:
        # check dictMatchState long match
        U32 const dictMatchIndexL = dictMatchIndexAndTagL >> ZSTD_SHORT_CACHE_TAG_BITS
        dictMatchL = dictBase + dictMatchIndexL
        assert(dictMatchL < dictEnd)

        if dictMatchL > dictStart and MEM_read64(dictMatchL) == MEM_read64(ip):
            mLength = ZSTD_count_2segments(ip+8, dictMatchL+8, iend, dictEnd, prefixLowest) + 8
            offset = (curr - dictMatchIndexL - dictIndexDelta)
            while ((ip>anchor) & (dictMatchL>dictStart)) and (ip[-1] == dictMatchL[-1]):
                ip -= 1
                dictMatchL -= 1
                mLength += 1
            raise GotoError('_match_found')  # python does not do goto. we are sorry.

    if matchIndexS > prefixLowestIndex:
        # short match  candidate
        if MEM_read32(match) == MEM_read32(ip):
            raise GotoError('_search_next_long')  # python does not do goto. we are sorry.
    elif dictTagsMatchS:
        # check dictMatchState short match
        U32 const dictMatchIndexS = dictMatchIndexAndTagS >> ZSTD_SHORT_CACHE_TAG_BITS
        match = dictBase + dictMatchIndexS
        matchIndexS = dictMatchIndexS + dictIndexDelta

        if match > dictStart and MEM_read32(match) == MEM_read32(ip):
            raise GotoError('_search_next_long')  # python does not do goto. we are sorry.

    ip += ((ip-anchor) >> kSearchStrength) + 1
    # #if defined(__aarch64__)
    PREFETCH_L1(ip+256)
    # #endif
    continue

    _search_next_long:
        pass  # TODO(snake): port the rest of this
    { size_t const hl3 = ZSTD_hashPtr(ip+1, hBitsL, 8)
    size_t const dictHashAndTagL3 = ZSTD_hashPtr(ip+1, dictHBitsL, 8)
    U32 const matchIndexL3 = hashLong[hl3]
    U32 const dictMatchIndexAndTagL3 = dictHashLong[dictHashAndTagL3 >> ZSTD_SHORT_CACHE_TAG_BITS]
    int const dictTagsMatchL3 = ZSTD_comparePackedTags(dictMatchIndexAndTagL3, dictHashAndTagL3)
    matchL3 = base + matchIndexL3
    hashLong[hl3] = curr + 1

    # check prefix long +1 match
    if (matchIndexL3 >= prefixLowestIndex) and (MEM_read64(matchL3) == MEM_read64(ip+1)):
        mLength = ZSTD_count(ip+9, matchL3+8, iend) + 8
        ip += 1
        offset = (ip-matchL3)
        while ((ip>anchor) & (matchL3>prefixLowest)) and (ip[-1] == matchL3[-1]):
            ip -= 1
            matchL3 -= 1
            mLength += 1
        raise GotoError('_match_found')  # python does not do goto. we are sorry.
    elif dictTagsMatchL3:
        # check dict long +1 match
        U32 const dictMatchIndexL3 = dictMatchIndexAndTagL3 >> ZSTD_SHORT_CACHE_TAG_BITS
        dictMatchL3 = dictBase + dictMatchIndexL3
        assert(dictMatchL3 < dictEnd)
        if dictMatchL3 > dictStart and MEM_read64(dictMatchL3) == MEM_read64(ip+1):
            mLength = ZSTD_count_2segments(ip+1+8, dictMatchL3+8, iend, dictEnd, prefixLowest) + 8
            ip += 1
            offset = (curr + 1 - dictMatchIndexL3 - dictIndexDelta)
            while ((ip>anchor) & (dictMatchL3>dictStart)) and (ip[-1] == dictMatchL3[-1]):
                ip -= 1
                dictMatchL3 -= 1
                mLength += 1
            raise GotoError('_match_found')  # python does not do goto. we are sorry.

# if no long +1 match, explore the short match we found
if matchIndexS < prefixLowestIndex:
    mLength = ZSTD_count_2segments(ip+4, match+4, iend, dictEnd, prefixLowest) + 4
    offset = (curr - matchIndexS)
    while ((ip>anchor) & (match>dictStart)) and (ip[-1] == match[-1]):
        ip -= 1
        match -= 1
        mLength += 1
else:
    mLength = ZSTD_count(ip+4, match+4, iend) + 4
    offset = (ip - match)
    while ((ip>anchor) & (match>prefixLowest)) and (ip[-1] == match[-1]):
        ip -= 1
        match -= 1
        mLength += 1

_match_found:
    pass  # TODO(snake): port the rest of this
offset_2 = offset_1
offset_1 = offset

def ZSTD_storeSeq(seqStore, anchor, anchor, iend, offset, mLength): ...

_match_stored:
    pass  # TODO(snake): port the rest of this
# match found
ip += mLength
anchor = ip

if ip <= ilimit:
    # Complementary insertion
    # done after iLimit test, as candidates could be > iend-8
    { U32 const indexToInsert = curr+2
    hashLong[ZSTD_hashPtr(base+indexToInsert, hBitsL, 8)] = indexToInsert
    hashLong[ZSTD_hashPtr(ip-2, hBitsL, 8)] = (ip-2-base)
    hashSmall[ZSTD_hashPtr(base+indexToInsert, hBitsS, mls)] = indexToInsert
    hashSmall[ZSTD_hashPtr(ip-1, hBitsS, mls)] = (ip-1-base)

# check immediate repcode
while ip <= ilimit:
    U32 const current2 = (ip-base)
    U32 const repIndex2 = current2 - offset_2
    repMatch2 = repIndex2 < prefixLowestIndex ?
    dictBase + repIndex2 - dictIndexDelta :
        pass  # TODO(snake): port the rest of this
    base + repIndex2
    if (ZSTD_index_overlap_check(prefixLowestIndex, repIndex2)) and (MEM_read32(repMatch2) == MEM_read32(ip)):
        const BYTE* const repEnd2 = repIndex2 < prefixLowestIndex ? dictEnd : iend
        size_t const repLength2 = ZSTD_count_2segments(ip+4, repMatch2+4, iend, repEnd2, prefixLowest) + 4
        tmpOffset = offset_2
        offset_2 = offset_1
        offset_1 = tmpOffset
        /* swap offset_2 <=> offset_1 */
        ZSTD_storeSeq(seqStore, 0, anchor, iend, REPCODE1_TO_OFFBASE, repLength2)
        hashSmall[ZSTD_hashPtr(ip, hBitsS, mls)] = current2
        hashLong[ZSTD_hashPtr(ip, hBitsL, 8)] = current2
        ip += repLength2
        anchor = ip
        continue
    break
/* while (ip < ilimit) */

# save reps for next block
rep[0] = offset_1
rep[1] = offset_2

# Return the last literals size
return (iend - anchor)

ZSTD_GEN_DFAST_FN = lambda dictMode, mls: None
static size_t ZSTD_compressBlock_doubleFast_##dictMode##_##mls( \ ZSTD_MatchState_t* ms, SeqStore_t* seqStore, U32 rep[ZSTD_REP_NUM], \ void const* src, size_t srcSize) \
{ \
return ZSTD_compressBlock_doubleFast_##dictMode##_generic(ms, seqStore, rep, src, srcSize, mls); \

def ZSTD_GEN_DFAST_FN(noDict):
    def ZSTD_GEN_DFAST_FN(noDict):
        def ZSTD_GEN_DFAST_FN(noDict):
            def ZSTD_GEN_DFAST_FN(noDict):

                def ZSTD_GEN_DFAST_FN(dictMatchState):
                    def ZSTD_GEN_DFAST_FN(dictMatchState):
                        def ZSTD_GEN_DFAST_FN(dictMatchState):
                            def ZSTD_GEN_DFAST_FN(dictMatchState):


                                def ZSTD_compressBlock_doubleFast(ms, seqStore, rep, src, srcSize) -> "size_t":
                                    mls = ms.cParams.minMatch
                                    match mls:
                                        case _:
                                            /* includes case 3 */
                                        case 4:
                                            return ZSTD_compressBlock_doubleFast_noDict_4(ms, seqStore, rep, src, srcSize)
                                        case 5:
                                            return ZSTD_compressBlock_doubleFast_noDict_5(ms, seqStore, rep, src, srcSize)
                                        case 6:
                                            return ZSTD_compressBlock_doubleFast_noDict_6(ms, seqStore, rep, src, srcSize)
                                        case 7:
                                            return ZSTD_compressBlock_doubleFast_noDict_7(ms, seqStore, rep, src, srcSize)


def ZSTD_compressBlock_doubleFast_dictMatchState(ms, seqStore, rep, src, srcSize) -> "size_t":
    mls = ms.cParams.minMatch
    match mls:
        case _:
            /* includes case 3 */
        case 4:
            return ZSTD_compressBlock_doubleFast_dictMatchState_4(ms, seqStore, rep, src, srcSize)
        case 5:
            return ZSTD_compressBlock_doubleFast_dictMatchState_5(ms, seqStore, rep, src, srcSize)
        case 6:
            return ZSTD_compressBlock_doubleFast_dictMatchState_6(ms, seqStore, rep, src, srcSize)
        case 7:
            return ZSTD_compressBlock_doubleFast_dictMatchState_7(ms, seqStore, rep, src, srcSize)


static
ZSTD_ALLOW_POINTER_OVERFLOW_ATTR
def ZSTD_compressBlock_doubleFast_extDict_generic(ms, seqStore, rep, src, srcSize, template) -> "size_t":
    ZSTD_compressionParameters const* cParams = ms.cParams
    U32* const hashLong = ms.hashTable
    U32 const hBitsL = cParams.hashLog
    U32* const hashSmall = ms.chainTable
    U32 const hBitsS = cParams.chainLog
    const BYTE* const istart = src
    ip = istart
    anchor = istart
    const BYTE* const iend = istart + srcSize
    const BYTE* const ilimit = iend - 8
    const BYTE* const base = ms.window.base
    endIndex = ((istart - base) + srcSize)
    lowLimit = ZSTD_getLowestMatchIndex(ms, endIndex, cParams.windowLog)
    dictStartIndex = lowLimit
    dictLimit = ms.window.dictLimit
    prefixStartIndex = (dictLimit > lowLimit) ? dictLimit : lowLimit
    const BYTE* const prefixStart = base + prefixStartIndex
    const BYTE* const dictBase = ms.window.dictBase
    const BYTE* const dictStart = dictBase + dictStartIndex
    const BYTE* const dictEnd = dictBase + prefixStartIndex
    offset_1 = rep[0], offset_2=rep[1]

    DEBUGLOG(5, "ZSTD_compressBlock_doubleFast_extDict_generic (srcSize=%zu)", srcSize)

    # if extDict is invalidated due to maxDistance, switch to "regular" variant
    if prefixStartIndex == dictStartIndex:
        return ZSTD_compressBlock_doubleFast(ms, seqStore, rep, src, srcSize)

    # Search Loop
    while ip < ilimit:
        { /* < instead of <=, because (ip+1) */
    hSmall = ZSTD_hashPtr(ip, hBitsS, mls)
    matchIndex = hashSmall[hSmall]
    const BYTE* const matchBase = matchIndex < prefixStartIndex ? dictBase : base
    match = matchBase + matchIndex

    hLong = ZSTD_hashPtr(ip, hBitsL, 8)
    matchLongIndex = hashLong[hLong]
    const BYTE* const matchLongBase = matchLongIndex < prefixStartIndex ? dictBase : base
    matchLong = matchLongBase + matchLongIndex

    curr = (ip-base)
    repIndex = curr + 1 - offset_1
    /* offset_1 expected <= curr +1 */
    const BYTE* const repBase = repIndex < prefixStartIndex ? dictBase : base
    const BYTE* const repMatch = repBase + repIndex
    mLength: "size_t" = None
    hashSmall[hSmall] = hashLong[hLong] = curr
    /* update hash table */

    if ((ZSTD_index_overlap_check(prefixStartIndex, repIndex)) & (offset_1 <= curr+1 - dictStartIndex)) /* note: we are searching at curr+1 */ and (MEM_read32(repMatch) == MEM_read32(ip+1)):
        repMatchEnd = repIndex < prefixStartIndex ? dictEnd : iend
        mLength = ZSTD_count_2segments(ip+1+4, repMatch+4, iend, repMatchEnd, prefixStart) + 4
        ip += 1
        ZSTD_storeSeq(seqStore, (ip-anchor), anchor, iend, REPCODE1_TO_OFFBASE, mLength)
    else:
        if (matchLongIndex > dictStartIndex) and (MEM_read64(matchLong) == MEM_read64(ip)):
            const BYTE* const matchEnd = matchLongIndex < prefixStartIndex ? dictEnd : iend
            const BYTE* const lowMatchPtr = matchLongIndex < prefixStartIndex ? dictStart : prefixStart
            offset: "U32" = None
            mLength = ZSTD_count_2segments(ip+8, matchLong+8, iend, matchEnd, prefixStart) + 8
            offset = curr - matchLongIndex
            while ((ip>anchor) & (matchLong>lowMatchPtr)) and (ip[-1] == matchLong[-1]):
                ip -= 1
                matchLong -= 1
                mLength += 1
            offset_2 = offset_1
            offset_1 = offset
            ZSTD_storeSeq(seqStore, (ip-anchor), anchor, iend, OFFSET_TO_OFFBASE(offset), mLength)

        elif (matchIndex > dictStartIndex) and (MEM_read32(match) == MEM_read32(ip)):
            size_t const h3 = ZSTD_hashPtr(ip+1, hBitsL, 8)
            U32 const matchIndex3 = hashLong[h3]
            const BYTE* const match3Base = matchIndex3 < prefixStartIndex ? dictBase : base
            match3 = match3Base + matchIndex3
            offset: "U32" = None
            hashLong[h3] = curr + 1
            if (matchIndex3 > dictStartIndex) and (MEM_read64(match3) == MEM_read64(ip+1)):
                const BYTE* const matchEnd = matchIndex3 < prefixStartIndex ? dictEnd : iend
                const BYTE* const lowMatchPtr = matchIndex3 < prefixStartIndex ? dictStart : prefixStart
                mLength = ZSTD_count_2segments(ip+9, match3+8, iend, matchEnd, prefixStart) + 8
                ip += 1
                offset = curr+1 - matchIndex3
                while ((ip>anchor) & (match3>lowMatchPtr)) and (ip[-1] == match3[-1]):
                    ip -= 1
                    match3 -= 1
                    mLength += 1
            else:
                const BYTE* const matchEnd = matchIndex < prefixStartIndex ? dictEnd : iend
                const BYTE* const lowMatchPtr = matchIndex < prefixStartIndex ? dictStart : prefixStart
                mLength = ZSTD_count_2segments(ip+4, match+4, iend, matchEnd, prefixStart) + 4
                offset = curr - matchIndex
                while ((ip>anchor) & (match>lowMatchPtr)) and (ip[-1] == match[-1]):
                    ip -= 1
                    match -= 1
                    mLength += 1
            offset_2 = offset_1
            offset_1 = offset
            ZSTD_storeSeq(seqStore, (ip-anchor), anchor, iend, OFFSET_TO_OFFBASE(offset), mLength)

        else:
            ip += ((ip-anchor) >> kSearchStrength) + 1
            continue

    # move to next sequence start
    ip += mLength
    anchor = ip

    if ip <= ilimit:
        # Complementary insertion
        # done after iLimit test, as candidates could be > iend-8
        { U32 const indexToInsert = curr+2
        hashLong[ZSTD_hashPtr(base+indexToInsert, hBitsL, 8)] = indexToInsert
        hashLong[ZSTD_hashPtr(ip-2, hBitsL, 8)] = (ip-2-base)
        hashSmall[ZSTD_hashPtr(base+indexToInsert, hBitsS, mls)] = indexToInsert
        hashSmall[ZSTD_hashPtr(ip-1, hBitsS, mls)] = (ip-1-base)

    # check immediate repcode
    while ip <= ilimit:
        U32 const current2 = (ip-base)
        U32 const repIndex2 = current2 - offset_2
        repMatch2 = repIndex2 < prefixStartIndex ? dictBase + repIndex2 : base + repIndex2
        if ((ZSTD_index_overlap_check(prefixStartIndex, repIndex2)) & (offset_2 <= current2 - dictStartIndex)) and (MEM_read32(repMatch2) == MEM_read32(ip)):
            const BYTE* const repEnd2 = repIndex2 < prefixStartIndex ? dictEnd : iend
            size_t const repLength2 = ZSTD_count_2segments(ip+4, repMatch2+4, iend, repEnd2, prefixStart) + 4
            U32 const tmpOffset = offset_2
            offset_2 = offset_1
            offset_1 = tmpOffset
            /* swap offset_2 <=> offset_1 */
            ZSTD_storeSeq(seqStore, 0, anchor, iend, REPCODE1_TO_OFFBASE, repLength2)
            hashSmall[ZSTD_hashPtr(ip, hBitsS, mls)] = current2
            hashLong[ZSTD_hashPtr(ip, hBitsL, 8)] = current2
            ip += repLength2
            anchor = ip
            continue
        break

# save reps for next block
rep[0] = offset_1
rep[1] = offset_2

# Return the last literals size
return (iend - anchor)

def ZSTD_GEN_DFAST_FN(extDict):
    def ZSTD_GEN_DFAST_FN(extDict):
        def ZSTD_GEN_DFAST_FN(extDict):
            def ZSTD_GEN_DFAST_FN(extDict):

                def ZSTD_compressBlock_doubleFast_extDict(ms, seqStore, rep, src, srcSize) -> "size_t":
                    U32 const mls = ms.cParams.minMatch
                    match mls:
                        case _:
                            /* includes case 3 */
                        case 4:
                            return ZSTD_compressBlock_doubleFast_extDict_4(ms, seqStore, rep, src, srcSize)
                        case 5:
                            return ZSTD_compressBlock_doubleFast_extDict_5(ms, seqStore, rep, src, srcSize)
                        case 6:
                            return ZSTD_compressBlock_doubleFast_extDict_6(ms, seqStore, rep, src, srcSize)
                        case 7:
                            return ZSTD_compressBlock_doubleFast_extDict_7(ms, seqStore, rep, src, srcSize)

# #endif /* ZSTD_EXCLUDE_DFAST_BLOCK_COMPRESSOR */
