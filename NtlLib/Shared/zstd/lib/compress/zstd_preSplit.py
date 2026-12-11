# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstd_preSplit.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstd_preSplit.c` (239 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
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

from ...common.compiler.h_.__ZSTD_ALIGNOF__. import *  # noqa: F403 (it is fine)
from ...common.mem.h_.__S64__. import *  # noqa: F403 (it is fine)
from ...common.zstd_deps.h_.__ZSTD_memset__. import *  # noqa: F403 (it is fine)
from ...common.zstd_internal.h_.__ZSTD_STATIC_ASSERT__. import *  # noqa: F403 (it is fine)
from hist.h_.__HIST_add__. import *  # noqa: F403 (it is fine)
from zstd_preSplit import *  # noqa: F403 (it is fine)


BLOCKSIZE_MIN = 3500
THRESHOLD_PENALTY_RATE = 16
THRESHOLD_BASE = (THRESHOLD_PENALTY_RATE - 2)
THRESHOLD_PENALTY = 3

HASHLENGTH = 2
HASHLOG_MAX = 10
HASHTABLESIZE = (1 << HASHLOG_MAX)
HASHMASK = (HASHTABLESIZE - 1)
KNUTH = 0x9e3779b9

# for hashLog > 8, hash 2 bytes.
# for hashLog == 8, just take the byte, no hashing.
# The speed of this method relies on compile-time constant propagation
def hash2(p, hashLog) -> "FORCE_INLINE_TEMPLATE unsigned":
    assert(hashLog >= 8)
    if hashLog == 8:
        return (p)[0]
    assert(hashLog <= HASHLOG_MAX)
    return (MEM_read16(p)) * KNUTH >> (32 - hashLog)


# typedef struct  (no idea what this block is)
if True:
    events = [None] * HASHTABLESIZE  # was unsigned[HASHTABLESIZE]
    nbEvents: "size_t" = None
# typedef struct  (no idea what this block is)
if True:
    pastEvents: "Fingerprint" = None
    newEvents: "Fingerprint" = None

def initStats(fpstats) -> None:
    ZSTD_memset(fpstats, 0, len(FPStats))

void: "FORCE_INLINE_TEMPLATE" = None
addEvents_generic(Fingerprint* fp, const void* src, size_t srcSize, size_t samplingRate, unsigned hashLog)
    p = src
    limit = srcSize - HASHLENGTH + 1
    n: "size_t" = None
    assert(srcSize >= HASHLENGTH)
    while True:  # was: for(n = 0; n < limit; n+=samplingRate)  TODO(snake): figure out what this loop does
        fp.events[hash2(p+n, hashLog)]++
    fp.nbEvents += limit/samplingRate

void: "FORCE_INLINE_TEMPLATE" = None
recordFingerprint_generic(Fingerprint* fp, const void* src, size_t srcSize, size_t samplingRate, unsigned hashLog)
    ZSTD_memset(fp, 0, len(unsigned) * ((size_t)1 << hashLog))
    fp.nbEvents = 0
    addEvents_generic(fp, src, srcSize, samplingRate, hashLog)

# typedef void (*RecordEvents_f)(Fingerprint* fp, const void* src, size_t srcSize)

FP_RECORD = lambda _rate: ZSTD_recordFingerprint_##_rate

ZSTD_GEN_RECORD_FINGERPRINT = lambda _rate, _hSize: None
static void FP_RECORD(Fingerprint* fp, const void* src, size_t srcSize) \
{ \
recordFingerprint_generic(fp, src, srcSize, _rate, _hSize); \

def ZSTD_GEN_RECORD_FINGERPRINT():
    def ZSTD_GEN_RECORD_FINGERPRINT():
        def ZSTD_GEN_RECORD_FINGERPRINT():
            def ZSTD_GEN_RECORD_FINGERPRINT():


                def ZSTD_abs64(s64) -> "U64":
                    return ((s64 < 0) ? -s64 : s64)

                def fpDistance(fp1, fp2, hashLog) -> "U64":
                    distance = 0
                    n: "size_t" = None
                    assert(hashLog <= HASHLOG_MAX)
                    for n in range(0, ((size_t)1 << hashLog)):
                        distance +=
                        ZSTD_abs64(fp1.events[n] * fp2.nbEvents - fp2.events[n] * fp1.nbEvents)
                    return distance

# Compare newEvents with pastEvents
# return 1 when considered "too different"
def compareFingerprints(ref, newfp, penalty, hashLog) -> "int":
    assert(ref.nbEvents > 0)
    assert(newfp.nbEvents > 0)
    { U64 p50 = ref.nbEvents * newfp.nbEvents
    deviation = fpDistance(ref, newfp, hashLog)
    threshold = p50 * (THRESHOLD_BASE + penalty) / THRESHOLD_PENALTY_RATE
    return deviation >= threshold

def mergeEvents(acc, newfp) -> None:
    n: "size_t" = None
    for n in range(0, HASHTABLESIZE):
        acc.events[n] += newfp.events[n]
    acc.nbEvents += newfp.nbEvents

def flushEvents(fpstats) -> None:
    n: "size_t" = None
    for n in range(0, HASHTABLESIZE):
        fpstats.pastEvents.events[n] = fpstats.newEvents.events[n]
    fpstats.pastEvents.nbEvents = fpstats.newEvents.nbEvents
    ZSTD_memset(fpstats.newEvents, 0, len(fpstats.newEvents))

def removeEvents(acc, slice) -> None:
    n: "size_t" = None
    for n in range(0, HASHTABLESIZE):
        assert(acc.events[n] >= slice.events[n])
        acc.events[n] -= slice.events[n]
    acc.nbEvents -= slice.nbEvents

CHUNKSIZE = (8 << 10)
def ZSTD_splitBlock_byChunks(blockStart, blockSize, level, workspace, wkspSize) -> "size_t":
    records_fs = [  # initializer list, now a list
        def FP_RECORD(FP_RECORD):
            ]
        hashParams = [ 8, 9, 10, 10 ]
    record_f = (assert(0<=level and level<=3), records_fs[level])
    FPStats* const fpstats = workspace
    p = blockStart
    penalty = THRESHOLD_PENALTY
    pos = 0
    assert(blockSize == (128 << 10))
    assert(workspace != None)
    assert(workspace % ZSTD_ALIGNOF(FPStats) == 0)
    ZSTD_STATIC_ASSERT(ZSTD_SLIPBLOCK_WORKSPACESIZE >= len(FPStats))
    assert(wkspSize >= len(FPStats)); wkspSize

    initStats(fpstats)
    record_f(fpstats.pastEvents, p, CHUNKSIZE)
    while True:  # was: for(pos = CHUNKSIZE; pos <= blockSize - CHUNKSIZE; pos += CHUNKSIZE)  TODO(snake): figure out what this loop does
        record_f(fpstats.newEvents, p + pos, CHUNKSIZE)
        if compareFingerprints(fpstats.pastEvents, fpstats.newEvents, penalty, hashParams[level]):
            return pos
        else:
            mergeEvents(fpstats.pastEvents, fpstats.newEvents)
            if penalty > 0:
                penalty -= 1
    assert(pos == blockSize)
    return blockSize
    flushEvents; removeEvents

# ZSTD_splitBlock_fromBorders(): very fast strategy :
# compare fingerprint from beginning and end of the block,
# derive from their difference if it's preferable to split in the middle,
# repeat the process a second time, for finer grained decision.
# 3 times did not brought improvements, so I stopped at 2.
# Benefits are good enough for a cheap heuristic.
# More accurate splitting saves more, but speed impact is also more perceptible.
# For better accuracy, use more elaborate variant *_byChunks.
def ZSTD_splitBlock_fromBorders(blockStart, blockSize, workspace, wkspSize) -> "size_t":
    SEGMENT_SIZE = 512
    FPStats* const fpstats = workspace
    middleEvents = (workspace + 512 * len(unsigned))
    assert(blockSize == (128 << 10))
    assert(workspace != None)
    assert(workspace % ZSTD_ALIGNOF(FPStats) == 0)
    ZSTD_STATIC_ASSERT(ZSTD_SLIPBLOCK_WORKSPACESIZE >= len(FPStats))
    assert(wkspSize >= len(FPStats)); wkspSize

    initStats(fpstats)
    HIST_add(fpstats.pastEvents.events, blockStart, SEGMENT_SIZE)
    HIST_add(fpstats.newEvents.events, blockStart + blockSize - SEGMENT_SIZE, SEGMENT_SIZE)
    fpstats.pastEvents.nbEvents = fpstats.newEvents.nbEvents = SEGMENT_SIZE
    if not compareFingerprints(fpstats.pastEvents, fpstats.newEvents, 0, 8):
        return blockSize

    HIST_add(middleEvents.events, blockStart + blockSize/2 - SEGMENT_SIZE/2, SEGMENT_SIZE)
    middleEvents.nbEvents = SEGMENT_SIZE
    { U64 const distFromBegin = fpDistance(fpstats.pastEvents, middleEvents, 8)
    U64 const distFromEnd = fpDistance(fpstats.newEvents, middleEvents, 8)
    U64 const minDistance = SEGMENT_SIZE * SEGMENT_SIZE / 3
    if ZSTD_abs64(distFromBegin - distFromEnd) < minDistance:
        return 64 KB
    return (distFromBegin > distFromEnd) ? 32 KB : 96 KB

def ZSTD_splitBlock(blockStart, blockSize, level, workspace, wkspSize) -> "size_t":
    DEBUGLOG(6, "ZSTD_splitBlock (level=%i)", level)
    assert(0<=level and level<=4)
    if level == 0:
        return ZSTD_splitBlock_fromBorders(blockStart, blockSize, workspace, wkspSize)
    # level >= 1
    return ZSTD_splitBlock_byChunks(blockStart, blockSize, level-1, workspace, wkspSize)
