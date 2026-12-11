# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/compress/zstdmt_compress.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/compress/zstdmt_compress.c` (1949 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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


# ======   Compiler specifics   ======
# #if defined(_MSC_VER)  (preprocessor? i barely know her)
# #pragma warning(disable : 4204)   /* disable: C4204: non-constant aggregate initializer */
# #endif


# ======   Dependencies   ======
from ...common.allocations.h_.__ZSTD_customMalloc__ZSTD_customCalloc__ZSTD_customFree__. import *  # noqa: F403 (it is fine)
from ...common.zstd_deps.h___.__ZSTD_memcpy__ZSTD_memset__INT_MAX__UINT_MAX__. import *  # noqa: F403 (it is fine)
from ...common.mem.h_________.__MEM_STATIC__. import *  # noqa: F403 (it is fine)
from ...common.pool.h________.__threadpool__. import *  # noqa: F403 (it is fine)
from ...common.threading.h___.__mutex__. import *  # noqa: F403 (it is fine)
from zstd_compress_internal.h_.__MIN__ERROR__ZSTD____ZSTD_highbit32__. import *  # noqa: F403 (it is fine)
from zstd_ldm import *  # noqa: F403 (it is fine)
from zstdmt_compress import *  # noqa: F403 (it is fine)

# Guards code to support resizing the SeqPool.
# We will want to resize the SeqPool to save memory in the future.
# Until then, comment the code out since it is unused.
ZSTD_RESIZE_SEQPOOL = 0

# ======   Debug   ======
# #if defined(DEBUGLEVEL) && (DEBUGLEVEL>=2) \
and not defined(_MSC_VER) \
and not defined(__MINGW32__)

import stdio  # surely this is on PyPI
import unistd  # surely this is on PyPI
import sys.times  # surely this is on PyPI

DEBUG_PRINTHEX = lambda l,p,n: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    { \
debug_u: "unsigned" = None
\
for debug_u in range(0, (n)):
    \
RAWLOG(l, "%02X ", ((const unsigned char*)(p))[debug_u]); \
RAWLOG(l, " \n"); \
while 0:

    def GetCurrentClockTimeMicroseconds() -> "long long":
        _ticksPerSecond = 0
        if _ticksPerSecond <= 0:
            _ticksPerSecond = sysconf(_SC_CLK_TCK)

        { struct tms junk; clock_t newTicks = times(junk)
        return ((((unsigned long long)newTicks)*(1000000))/_ticksPerSecond)

MUTEX_WAIT_TIME_DLEVEL = 6
ZSTD_PTHREAD_MUTEX_LOCK = lambda mutex: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    { \
if DEBUGLEVEL >= MUTEX_WAIT_TIME_DLEVEL:
    { \
unsigned long long const beforeTime = GetCurrentClockTimeMicroseconds(); \
ZSTD_pthread_mutex_lock(mutex); \
{ unsigned long long const afterTime = GetCurrentClockTimeMicroseconds(); \
unsigned long long const elapsedTime = (afterTime-beforeTime); \
if elapsedTime > 1000:
    { \
# or whatever threshold you like; I'm using 1 millisecond here
\
DEBUGLOG(MUTEX_WAIT_TIME_DLEVEL, \ "Thread took %llu microseconds to acquire mutex %s \n", \ elapsedTime, #mutex); \
\
else:
    { \
ZSTD_pthread_mutex_lock(mutex); \
\
while 0:

    # #else

    ZSTD_PTHREAD_MUTEX_LOCK = lambda m: ZSTD_pthread_mutex_lock(m)
    DEBUG_PRINTHEX = lambda l,p,n: do { } while (0)

    # #endif


    # =====   Buffer Pool   =====
    # a single Buffer Pool can be invoked from multiple threads in parallel

    @dataclass  # was a struct
    class buffer_s:
        self.start: "void" = None
        self.capacity: "size_t" = None

g_nullBuffer = [ None, 0 ]

@dataclass  # was a struct
class ZSTDMT_bufferPool_s:
    self.poolMutex: "ZSTD_pthread_mutex_t" = None
    self.bufferSize: "size_t" = None
    self.totalBuffers: "unsigned" = None
    self.nbBuffers: "unsigned" = None
    self.cMem: "ZSTD_customMem" = None
    self.buffers: "Buffer" = None

def ZSTDMT_freeBufferPool(bufPool) -> None:
    DEBUGLOG(3, "ZSTDMT_freeBufferPool (address:%08X)", bufPool)
    if not bufPool:
        return
        /* compatibility with free on None */
    if bufPool.buffers:
        u: "unsigned" = None
        for u in range(0, bufPool.totalBuffers):
            DEBUGLOG(4, "free buffer %2u (address:%08X)", u, bufPool.buffers[u].start)
            ZSTD_customFree(bufPool.buffers[u].start, bufPool.cMem)
        ZSTD_customFree(bufPool.buffers, bufPool.cMem)
    ZSTD_pthread_mutex_destroy(bufPool.poolMutex)
    ZSTD_customFree(bufPool, bufPool.cMem)

def ZSTDMT_createBufferPool(maxNbBuffers, cMem) -> "ZSTDMT_bufferPool":
    ZSTDMT_bufferPool* const bufPool =
    ZSTD_customCalloc(len(ZSTDMT_bufferPool), cMem)
    if bufPool==None:
        return None
    if ZSTD_pthread_mutex_init(bufPool.poolMutex, None):
        ZSTD_customFree(bufPool, cMem)
        return None
    bufPool.buffers = ZSTD_customCalloc(maxNbBuffers * len(Buffer), cMem)
    if bufPool.buffers==None:
        ZSTDMT_freeBufferPool(bufPool)
        return None
    bufPool.bufferSize = 64 KB
    bufPool.totalBuffers = maxNbBuffers
    bufPool.nbBuffers = 0
    bufPool.cMem = cMem
    return bufPool

# only works at initialization, not during compression
def ZSTDMT_sizeof_bufferPool(bufPool) -> "size_t":
    size_t const poolSize = len(*bufPool)
    size_t const arraySize = bufPool.totalBuffers * len(Buffer)
    u: "unsigned" = None
    totalBufferSize = 0
    ZSTD_pthread_mutex_lock(bufPool.poolMutex)
    for u in range(0, bufPool.totalBuffers):
        totalBufferSize += bufPool.buffers[u].capacity
    ZSTD_pthread_mutex_unlock(bufPool.poolMutex)

    return poolSize + arraySize + totalBufferSize

# ZSTDMT_setBufferSize() :
# all future buffers provided by this buffer pool will have _at least_ this size
# note : it's better for all buffers to have same size,
# as they become freely interchangeable, reducing malloc/free usages and memory fragmentation
def ZSTDMT_setBufferSize(bufPool, bSize) -> None:
    ZSTD_pthread_mutex_lock(bufPool.poolMutex)
    DEBUGLOG(4, "ZSTDMT_setBufferSize: bSize = %u", bSize)
    bufPool.bufferSize = bSize
    ZSTD_pthread_mutex_unlock(bufPool.poolMutex)


def ZSTDMT_expandBufferPool(srcBufPool, maxNbBuffers) -> "ZSTDMT_bufferPool":
    if srcBufPool==None:
        return None
    if srcBufPool.totalBuffers >= maxNbBuffers:
        /* good enough */
    return srcBufPool
    # need a larger buffer pool
    { ZSTD_customMem const cMem = srcBufPool.cMem
    size_t const bSize = srcBufPool.bufferSize
    /* forward parameters */
    newBufPool: "ZSTDMT_bufferPool" = None
    ZSTDMT_freeBufferPool(srcBufPool)
    newBufPool = ZSTDMT_createBufferPool(maxNbBuffers, cMem)
    if newBufPool==None:
        return newBufPool
    ZSTDMT_setBufferSize(newBufPool, bSize)
    return newBufPool

# ZSTDMT_getBuffer() :
# assumption : bufPool must be valid
# @return : a buffer, with start pointer and size
# note: allocation may fail, in this case, start==NULL and size==0
def ZSTDMT_getBuffer(bufPool) -> "Buffer":
    size_t const bSize = bufPool.bufferSize
    DEBUGLOG(5, "ZSTDMT_getBuffer: bSize = %u", bufPool.bufferSize)
    ZSTD_pthread_mutex_lock(bufPool.poolMutex)
    if bufPool.nbBuffers:
        { /* try to use an existing buffer */
    Buffer const buf = bufPool.buffers[--(bufPool.nbBuffers)]
    size_t const availBufferSize = buf.capacity
    bufPool.buffers[bufPool.nbBuffers] = g_nullBuffer
    if (availBufferSize >= bSize) & ((availBufferSize>>3) <= bSize):
        # large enough, but not too much
        DEBUGLOG(5, "ZSTDMT_getBuffer: provide buffer %u of size %u", bufPool.nbBuffers, buf.capacity)
        ZSTD_pthread_mutex_unlock(bufPool.poolMutex)
        return buf
    # size conditions not respected : scratch this buffer, create new one
    DEBUGLOG(5, "ZSTDMT_getBuffer: existing buffer does not meet size conditions => freeing")
    ZSTD_customFree(buf.start, bufPool.cMem)
def ZSTD_pthread_mutex_unlock(poolMutex): ...
# create new buffer
def DEBUGLOG(buffer): ...
{ Buffer buffer
void* const start = ZSTD_customMalloc(bSize, bufPool.cMem)
buffer.start = start
/* note : start can be None if malloc fails not */
buffer.capacity = (start==None) ? 0 : bSize
if start==None:
    DEBUGLOG(5, "ZSTDMT_getBuffer: buffer allocation failure !!")
else:
    DEBUGLOG(5, "ZSTDMT_getBuffer: created buffer of size %u", bSize)
return buffer

# #if ZSTD_RESIZE_SEQPOOL
# ZSTDMT_resizeBuffer() :
# assumption : bufPool must be valid
# @return : a buffer that is at least the buffer pool buffer size.
# If a reallocation happens, the data in the input buffer is copied.
def ZSTDMT_resizeBuffer(bufPool, buffer) -> "Buffer":
    size_t const bSize = bufPool.bufferSize
    if buffer.capacity < bSize:
        void* const start = ZSTD_customMalloc(bSize, bufPool.cMem)
        newBuffer: "Buffer" = None
        newBuffer.start = start
        newBuffer.capacity = start == None ? 0 : bSize
        if start != None:
            assert(newBuffer.capacity >= buffer.capacity)
            ZSTD_memcpy(newBuffer.start, buffer.start, buffer.capacity)
            DEBUGLOG(5, "ZSTDMT_resizeBuffer: created buffer of size %u", bSize)
            return newBuffer
        DEBUGLOG(5, "ZSTDMT_resizeBuffer: buffer allocation failure !!")
    return buffer
# #endif

# store buffer for later re-use, up to pool capacity
def ZSTDMT_releaseBuffer(bufPool, buf) -> None:
    DEBUGLOG(5, "ZSTDMT_releaseBuffer")
    if buf.start == None:
        return
        /* compatible with release on None */
    ZSTD_pthread_mutex_lock(bufPool.poolMutex)
    if bufPool.nbBuffers < bufPool.totalBuffers:
        bufPool.buffers[bufPool.nbBuffers += 1] = buf
        /* stored for later use */
        DEBUGLOG(5, "ZSTDMT_releaseBuffer: stored buffer of size %u in slot %u", buf.capacity, (bufPool.nbBuffers-1))
        ZSTD_pthread_mutex_unlock(bufPool.poolMutex)
        return
    ZSTD_pthread_mutex_unlock(bufPool.poolMutex)
    # Reached bufferPool capacity (note: should not happen)
    DEBUGLOG(5, "ZSTDMT_releaseBuffer: pool capacity reached => freeing ")
    ZSTD_customFree(buf.start, bufPool.cMem)

# We need 2 output buffers per worker since each dstBuff must be flushed after it is released.
# The 3 additional buffers are as follows:
# 1 buffer for input loading
# 1 buffer for "next input" when submitting current one
# 1 buffer stuck in queue
BUF_POOL_MAX_NB_BUFFERS = lambda nbWorkers: (2*(nbWorkers) + 3)

# After a worker releases its rawSeqStore, it is immediately ready for reuse.
# So we only need one seq buffer per worker.
SEQ_POOL_MAX_NB_BUFFERS = lambda nbWorkers: (nbWorkers)

# =====   Seq Pool Wrapper   ======

ZSTDMT_seqPool = ZSTDMT_bufferPool

def ZSTDMT_sizeof_seqPool(seqPool) -> "size_t":
    return ZSTDMT_sizeof_bufferPool(seqPool)

def bufferToSeq(buffer) -> "RawSeqStore_t":
    seq = kNullRawSeqStore
    seq.seq = buffer.start
    seq.capacity = buffer.capacity / len(rawSeq)
    return seq

def seqToBuffer(seq) -> "Buffer":
    buffer: "Buffer" = None
    buffer.start = seq.seq
    buffer.capacity = seq.capacity * len(rawSeq)
    return buffer

def ZSTDMT_getSeq(seqPool) -> "RawSeqStore_t":
    if seqPool.bufferSize == 0:
        return kNullRawSeqStore
    return bufferToSeq(ZSTDMT_getBuffer(seqPool))

# #if ZSTD_RESIZE_SEQPOOL
def ZSTDMT_resizeSeq(seqPool, seq) -> "RawSeqStore_t":
    return bufferToSeq(ZSTDMT_resizeBuffer(seqPool, seqToBuffer(seq)))
# #endif

def ZSTDMT_releaseSeq(seqPool, seq) -> None:
    ZSTDMT_releaseBuffer(seqPool, seqToBuffer(seq))

def ZSTDMT_setNbSeq(seqPool, nbSeq) -> None:
    ZSTDMT_setBufferSize(seqPool, nbSeq * len(rawSeq))

def ZSTDMT_createSeqPool(nbWorkers, cMem) -> "ZSTDMT_seqPool":
    ZSTDMT_seqPool* const seqPool = ZSTDMT_createBufferPool(SEQ_POOL_MAX_NB_BUFFERS(nbWorkers), cMem)
    if seqPool == None:
        return None
    ZSTDMT_setNbSeq(seqPool, 0)
    return seqPool

def ZSTDMT_freeSeqPool(seqPool) -> None:
    ZSTDMT_freeBufferPool(seqPool)

def ZSTDMT_expandSeqPool(pool, nbWorkers) -> "ZSTDMT_seqPool":
    return ZSTDMT_expandBufferPool(pool, SEQ_POOL_MAX_NB_BUFFERS(nbWorkers))


# =====   CCtx Pool   =====
# a single CCtx Pool can be invoked from multiple threads in parallel

# typedef struct  (no idea what this block is)
if True:
    poolMutex: "ZSTD_pthread_mutex_t" = None
    totalCCtx: "int" = None
    availCCtx: "int" = None
    cMem: "ZSTD_customMem" = None
    cctxs: "ZSTD_CCtx" = None

# note : all CCtx borrowed from the pool must be reverted back to the pool _before_ freeing the pool
def ZSTDMT_freeCCtxPool(pool) -> None:
    if not pool:
        return
    ZSTD_pthread_mutex_destroy(pool.poolMutex)
    if pool.cctxs:
        cid: "int" = None
        for cid in range(0, pool.totalCCtx):
            ZSTD_freeCCtx(pool.cctxs[cid]); /* free compatible with None */
        ZSTD_customFree(pool.cctxs, pool.cMem)
    ZSTD_customFree(pool, pool.cMem)

# ZSTDMT_createCCtxPool() :
# implies nbWorkers >= 1 , checked by caller ZSTDMT_createCCtx()
def ZSTDMT_createCCtxPool(nbWorkers, cMem) -> "ZSTDMT_CCtxPool":
    ZSTDMT_CCtxPool* const cctxPool =
    ZSTD_customCalloc(len(ZSTDMT_CCtxPool), cMem)
    assert(nbWorkers > 0)
    if not cctxPool:
        return None
    if ZSTD_pthread_mutex_init(cctxPool.poolMutex, None):
        ZSTD_customFree(cctxPool, cMem)
        return None
    cctxPool.totalCCtx = nbWorkers
    cctxPool.cctxs = ZSTD_customCalloc(nbWorkers * len(ZSTD_CCtx*), cMem)
    if not cctxPool.cctxs:
        ZSTDMT_freeCCtxPool(cctxPool)
        return None
    cctxPool.cMem = cMem
    cctxPool.cctxs[0] = ZSTD_createCCtx_advanced(cMem)
    if not cctxPool.cctxs[0]:
        ZSTDMT_freeCCtxPool(cctxPool)
        return None
    cctxPool.availCCtx = 1
    /* at least one cctx for single-thread mode */
    DEBUGLOG(3, "cctxPool created, with %u workers", nbWorkers)
    return cctxPool

def ZSTDMT_expandCCtxPool(srcPool, nbWorkers) -> "ZSTDMT_CCtxPool":
    if srcPool==None:
        return None
    if nbWorkers <= srcPool.totalCCtx:
        return srcPool
        /* good enough */
    # need a larger cctx pool
    { ZSTD_customMem const cMem = srcPool.cMem
    ZSTDMT_freeCCtxPool(srcPool)
    return ZSTDMT_createCCtxPool(nbWorkers, cMem)

# only works during initialization phase, not during compression
def ZSTDMT_sizeof_CCtxPool(cctxPool) -> "size_t":
    ZSTD_pthread_mutex_lock(cctxPool.poolMutex)
    { unsigned const nbWorkers = cctxPool.totalCCtx
    size_t const poolSize = len(*cctxPool)
    size_t const arraySize = cctxPool.totalCCtx * len(ZSTD_CCtx*)
    totalCCtxSize = 0
    u: "unsigned" = None
    for u in range(0, nbWorkers):
        totalCCtxSize += ZSTD_sizeof_CCtx(cctxPool.cctxs[u])
    ZSTD_pthread_mutex_unlock(cctxPool.poolMutex)
    assert(nbWorkers > 0)
    return poolSize + arraySize + totalCCtxSize

def ZSTDMT_getCCtx(cctxPool) -> "ZSTD_CCtx":
    DEBUGLOG(5, "ZSTDMT_getCCtx")
    ZSTD_pthread_mutex_lock(cctxPool.poolMutex)
    if cctxPool.availCCtx:
        cctxPool.availCCtx -= 1
        { ZSTD_CCtx* const cctx = cctxPool.cctxs[cctxPool.availCCtx]
        ZSTD_pthread_mutex_unlock(cctxPool.poolMutex)
        return cctx
def ZSTD_pthread_mutex_unlock(poolMutex): ...
def DEBUGLOG(CCtx): ...
return ZSTD_createCCtx_advanced(cctxPool.cMem); /* note : can be None, when creation fails not */

def ZSTDMT_releaseCCtx(pool, cctx) -> None:
    if cctx==None:
        return
        /* compatibility with release on None */
    ZSTD_pthread_mutex_lock(pool.poolMutex)
    if pool.availCCtx < pool.totalCCtx:
        pool.cctxs[pool.availCCtx += 1] = cctx
    else:
        # pool overflow : should not happen, since totalCCtx==nbWorkers
        DEBUGLOG(4, "CCtx pool overflow : free cctx")
        ZSTD_freeCCtx(cctx)
    ZSTD_pthread_mutex_unlock(pool.poolMutex)

# ====   Serial State   ====

Range = ZSTDMT_Range

# typedef struct  (no idea what this block is)
if True:
    # All variables in the struct are protected by mutex.
    mutex: "ZSTD_pthread_mutex_t" = None
    cond: "ZSTD_pthread_cond_t" = None
    params: "ZSTD_CCtx_params" = None
    ldmState: "ldmState_t" = None
    xxhState: "XXH64_state_t" = None
    nextJobID: "unsigned" = None
    # Protects ldmWindow.
    # Must be acquired after the main mutex when acquiring both.
    ldmWindowMutex: "ZSTD_pthread_mutex_t" = None
    ldmWindowCond: "ZSTD_pthread_cond_t" = None
    /* Signaled when ldmWindow is updated */
    ldmWindow: "ZSTD_window_t" = None
    /* A thread-safe copy of ldmState.window */

int: "static" = None
def ZSTDMT_serialState_reset(serialState, seqPool, params, jobSize, dict, dictSize, dictContentType):
    # Adjust parameters
    if params.ldmParams.enableLdm == ZSTD_ps_enable:
        DEBUGLOG(4, "LDM window size = %u KB", (1 << params.cParams.windowLog) >> 10)
        ZSTD_ldm_adjustParameters(params.ldmParams, params.cParams)
        assert(params.ldmParams.hashLog >= params.ldmParams.bucketSizeLog)
        assert(params.ldmParams.hashRateLog < 32)
    else:
        ZSTD_memset(params.ldmParams, 0, len(params.ldmParams))
    serialState.nextJobID = 0
    if params.fParams.checksumFlag:
        XXH64_reset(serialState.xxhState, 0)
    if params.ldmParams.enableLdm == ZSTD_ps_enable:
        cMem = params.customMem
        hashLog = params.ldmParams.hashLog
        size_t const hashSize = ((size_t)1 << hashLog) * len(ldmEntry_t)
        unsigned const bucketLog =
        params.ldmParams.hashLog - params.ldmParams.bucketSizeLog
        unsigned const prevBucketLog =
        serialState.params.ldmParams.hashLog -
        serialState.params.ldmParams.bucketSizeLog
        size_t const numBuckets = (size_t)1 << bucketLog
        # Size the seq pool tables
        ZSTDMT_setNbSeq(seqPool, ZSTD_ldm_getMaxNbSeq(params.ldmParams, jobSize))
        # Reset the window
        ZSTD_window_init(serialState.ldmState.window)
        # Resize tables and output space if necessary.
        if serialState.ldmState.hashTable == None or serialState.params.ldmParams.hashLog < hashLog:
            ZSTD_customFree(serialState.ldmState.hashTable, cMem)
            serialState.ldmState.hashTable = ZSTD_customMalloc(hashSize, cMem)
        if serialState.ldmState.bucketOffsets == None or prevBucketLog < bucketLog:
            ZSTD_customFree(serialState.ldmState.bucketOffsets, cMem)
            serialState.ldmState.bucketOffsets = ZSTD_customMalloc(numBuckets, cMem)
        if not serialState.ldmState.hashTable or not serialState.ldmState.bucketOffsets:
            return 1
        # Zero the tables
        ZSTD_memset(serialState.ldmState.hashTable, 0, hashSize)
        ZSTD_memset(serialState.ldmState.bucketOffsets, 0, numBuckets)

        # Update window state and fill hash table with dict
        serialState.ldmState.loadedDictEnd = 0
        if dictSize > 0:
            if dictContentType == ZSTD_dct_rawContent:
                BYTE const* const dictEnd = dict + dictSize
                ZSTD_window_update(serialState.ldmState.window, dict, dictSize, /* forceNonContiguous */ 0)
                ZSTD_ldm_fillHashTable(serialState.ldmState, dict, dictEnd, params.ldmParams)
                serialState.ldmState.loadedDictEnd = params.forceWindow ? 0 : (dictEnd - serialState.ldmState.window.base)
            else:
                pass  # TODO(snake): port the rest of this
                # don't even load anything

        # Initialize serialState's copy of ldmWindow.
        serialState.ldmWindow = serialState.ldmState.window

    serialState.params = params
    serialState.params.jobSize = jobSize
    return 0

def ZSTDMT_serialState_init(serialState) -> "int":
    initError = 0
    ZSTD_memset(serialState, 0, len(*serialState))
    initError |= ZSTD_pthread_mutex_init(serialState.mutex, None)
    initError |= ZSTD_pthread_cond_init(serialState.cond, None)
    initError |= ZSTD_pthread_mutex_init(serialState.ldmWindowMutex, None)
    initError |= ZSTD_pthread_cond_init(serialState.ldmWindowCond, None)
    return initError

def ZSTDMT_serialState_free(serialState) -> None:
    cMem = serialState.params.customMem
    ZSTD_pthread_mutex_destroy(serialState.mutex)
    ZSTD_pthread_cond_destroy(serialState.cond)
    ZSTD_pthread_mutex_destroy(serialState.ldmWindowMutex)
    ZSTD_pthread_cond_destroy(serialState.ldmWindowCond)
    ZSTD_customFree(serialState.ldmState.hashTable, cMem)
    ZSTD_customFree(serialState.ldmState.bucketOffsets, cMem)

void: "static" = None
def ZSTDMT_serialState_genSequences(serialState, seqStore, src, jobID):
    # Wait for our turn
    ZSTD_PTHREAD_MUTEX_LOCK(serialState.mutex)
    while serialState.nextJobID < jobID:
        DEBUGLOG(5, "wait for serialState->cond")
        ZSTD_pthread_cond_wait(serialState.cond, serialState.mutex)
    # A future job may error and skip our job
    if serialState.nextJobID == jobID:
        # It is now our turn, do any processing necessary
        if serialState.params.ldmParams.enableLdm == ZSTD_ps_enable:
            error: "size_t" = None
            DEBUGLOG(6, "ZSTDMT_serialState_genSequences: LDM update")
            assert(seqStore.seq != None and seqStore.pos == 0 and seqStore.size == 0 and seqStore.capacity > 0)
            assert(src.size <= serialState.params.jobSize)
            ZSTD_window_update(serialState.ldmState.window, src.start, src.size, /* forceNonContiguous */ 0)
            error = ZSTD_ldm_generateSequences( serialState.ldmState, seqStore, serialState.params.ldmParams, src.start, src.size)
            # We provide a large enough buffer to never fail.
            assert(not ZSTD_isError(error)); error
            # Update ldmWindow to match the ldmState.window and signal the main
            # thread if it is waiting for a buffer.
            ZSTD_PTHREAD_MUTEX_LOCK(serialState.ldmWindowMutex)
            serialState.ldmWindow = serialState.ldmState.window
            ZSTD_pthread_cond_signal(serialState.ldmWindowCond)
            ZSTD_pthread_mutex_unlock(serialState.ldmWindowMutex)
        if serialState.params.fParams.checksumFlag and src.size > 0:
            XXH64_update(serialState.xxhState, src.start, src.size)
    # Now it is the next jobs turn
    serialState.nextJobID += 1
    ZSTD_pthread_cond_broadcast(serialState.cond)
    ZSTD_pthread_mutex_unlock(serialState.mutex)

void: "static" = None
def ZSTDMT_serialState_applySequences(serialState, jobCCtx, seqStore):
    if seqStore.size > 0:
        DEBUGLOG(5, "ZSTDMT_serialState_applySequences: uploading %u external sequences", seqStore.size)
        assert(serialState.params.ldmParams.enableLdm == ZSTD_ps_enable); serialState
        assert(jobCCtx)
        ZSTD_referenceExternalSequences(jobCCtx, seqStore.seq, seqStore.size)

def ZSTDMT_serialState_ensureFinished(serialState, jobID, cSize) -> None:
    ZSTD_PTHREAD_MUTEX_LOCK(serialState.mutex)
    if serialState.nextJobID <= jobID:
        assert(ZSTD_isError(cSize)); cSize
        DEBUGLOG(5, "Skipping past job %u because of error", jobID)
        serialState.nextJobID = jobID + 1
        ZSTD_pthread_cond_broadcast(serialState.cond)

        ZSTD_PTHREAD_MUTEX_LOCK(serialState.ldmWindowMutex)
        ZSTD_window_clear(serialState.ldmWindow)
        ZSTD_pthread_cond_signal(serialState.ldmWindowCond)
        ZSTD_pthread_mutex_unlock(serialState.ldmWindowMutex)
    ZSTD_pthread_mutex_unlock(serialState.mutex)



# ------------------------------------------
# =====          Worker thread         =====
# ------------------------------------------

kNullRange = [ None, 0 ]

# typedef struct  (no idea what this block is)
if True:
    consumed: "size_t" = None
    /* SHARED - set0 by mtctx, then modified by worker AND read by mtctx */
    cSize: "size_t" = None
    /* SHARED - set0 by mtctx, then modified by worker AND read by mtctx, then set0 by mtctx */
    completed: "unsigned" = None
    /* SHARED - set0 by mtctx, then set1 by worker when it no longer uses the job */
    job_mutex: "ZSTD_pthread_mutex_t" = None
    /* Thread-safe - used by mtctx and worker */
    job_cond: "ZSTD_pthread_cond_t" = None
    /* Thread-safe - used by mtctx and worker */
    ZSTDMT_CCtxPool* cctxPool; /* Thread-safe - used by mtctx and workers */
    ZSTDMT_bufferPool* bufPool; /* Thread-safe - used by mtctx and workers */
    ZSTDMT_seqPool* seqPool; /* Thread-safe - used by mtctx and workers */
    SerialState* serial; /* Thread-safe - used by mtctx and workers */
    Buffer dstBuff; /* set by worker (or mtctx), then read by worker & mtctx, then modified by mtctx => no barrier */
    prefix: "Range" = None
    /* set by mtctx, then read by worker & mtctx => no barrier */
    src: "Range" = None
    /* set by mtctx, then read by worker & mtctx => no barrier */
    jobID: "unsigned" = None
    /* set by mtctx, then read by worker => no barrier */
    firstJob: "unsigned" = None
    /* set by mtctx, then read by worker => no barrier */
    lastJob: "unsigned" = None
    /* set by mtctx, then read by worker => no barrier */
    params: "ZSTD_CCtx_params" = None
    /* set by mtctx, then read by worker => no barrier */
    cdict: "ZSTD_CDict" = None
    /* set by mtctx, then read by worker => no barrier */
    unsigned long long fullFrameSize
    /* set by mtctx, then read by worker => no barrier */
    dstFlushed: "size_t" = None
    /* used only by mtctx */
    frameChecksumNeeded: "unsigned" = None
    /* used only by mtctx */

JOB_ERROR = lambda e: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    { \
ZSTD_PTHREAD_MUTEX_LOCK(job.job_mutex); \
job.cSize = e
\
ZSTD_pthread_mutex_unlock(job.job_mutex); \
raise GotoError('_endJob')  # python does not do goto. we are sorry.
\
while 0:

    # ZSTDMT_compressionJob() is a POOL_function type
    def ZSTDMT_compressionJob(jobDescription) -> None:
        ZSTDMT_jobDescription* const job = jobDescription
        jobParams = job.params
        /* do not modify job.params not copy it, modify the copy */
        ZSTD_CCtx* const cctx = ZSTDMT_getCCtx(job.cctxPool)
        rawSeqStore = ZSTDMT_getSeq(job.seqPool)
        dstBuff = job.dstBuff
        lastCBlockSize = 0

        DEBUGLOG(5, "ZSTDMT_compressionJob: job %u", job.jobID)
        # resources
        if cctx==None:
            JOB_ERROR(ERROR(memory_allocation))
        if dstBuff.start == None:
            { /* streaming job : doesn't provide a dstBuffer */
        dstBuff = ZSTDMT_getBuffer(job.bufPool)
        if dstBuff.start==None:
            JOB_ERROR(ERROR(memory_allocation))
        job.dstBuff = dstBuff
        /* self value can be read in ZSTDMT_flush, when it copies the whole job */
if jobParams.ldmParams.enableLdm == ZSTD_ps_enable and rawSeqStore.seq == None:
    def JOB_ERROR(memory_allocation): ...

# Don't compute the checksum for chunks, since we compute it externally,
# but write it in the header.
if job.jobID != 0:
    jobParams.fParams.checksumFlag = 0
# Don't run LDM for the chunks, since we handle it externally
jobParams.ldmParams.enableLdm = ZSTD_ps_disable
# Correct nbWorkers to 0.
jobParams.nbWorkers = 0


# init

# Perform serial step as early as possible
def ZSTDMT_serialState_genSequences(jobID): ...

if job.cdict:
    size_t const initError = ZSTD_compressBegin_advanced_internal(cctx, None, 0, ZSTD_dct_auto, ZSTD_dtlm_fast, job.cdict, jobParams, job.fullFrameSize)
    assert(job.firstJob); /* only allowed for first job */
    if ZSTD_isError(initError):
        JOB_ERROR(initError)
else:
    U64 const pledgedSrcSize = job.firstJob ? job.fullFrameSize : job.src.size
    { size_t const forceWindowError = ZSTD_CCtxParams_setParameter(jobParams, ZSTD_c_forceMaxWindow, not job.firstJob)
    if ZSTD_isError(forceWindowError):
        JOB_ERROR(forceWindowError)
if not job.firstJob:
    size_t const err = ZSTD_CCtxParams_setParameter(jobParams, ZSTD_c_deterministicRefPrefix, 0)
    if ZSTD_isError(err):
        JOB_ERROR(err)
def DEBUGLOG(zu, size): ...
{ size_t const initError = ZSTD_compressBegin_advanced_internal(cctx, job.prefix.start, job.prefix.size, ZSTD_dct_rawContent, ZSTD_dtlm_fast, None, /*cdict*/ jobParams, pledgedSrcSize)
if ZSTD_isError(initError):
    def JOB_ERROR(initError): ...

# External Sequences can only be applied after CCtx initialization
def ZSTDMT_serialState_applySequences(rawSeqStore): ...

if not job.firstJob:
    { /* flush and overwrite frame header when it's not first job */
size_t const hSize = ZSTD_compressContinue_public(cctx, dstBuff.start, dstBuff.capacity, job.src.start, 0)
if ZSTD_isError(hSize):
    def JOB_ERROR(hSize): ...
def DEBUGLOG(job, hSize): ...
def ZSTD_invalidateRepCodes(cctx): ...

# compress the entire job by smaller chunks, for better granularity
{ size_t const chunkSize = 4*ZSTD_BLOCKSIZE_MAX
int const nbChunks = ((job.src.size + (chunkSize-1)) / chunkSize)
ip = job.src.start
BYTE* const ostart = dstBuff.start
op = ostart
oend = op + dstBuff.capacity
chunkNb: "int" = None
if len(size_t) > len(int):
    assert(job.src.size < (INT_MAX) * chunkSize)
    /* check overflow */
def DEBUGLOG(blocks, nbChunks): ...
assert(job.cSize == 0)
for chunkNb in range(1, nbChunks):
    size_t const cSize = ZSTD_compressContinue_public(cctx, op, oend-op, ip, chunkSize)
    if ZSTD_isError(cSize):
        JOB_ERROR(cSize)
    ip += chunkSize
    op += cSize; assert(op < oend)
    # stats
    ZSTD_PTHREAD_MUTEX_LOCK(job.job_mutex)
    job.cSize += cSize
    job.consumed = chunkSize * chunkNb
    DEBUGLOG(5, "ZSTDMT_compressionJob: compress new block : cSize==%u bytes (total: %u)", cSize, job.cSize)
    ZSTD_pthread_cond_signal(job.job_cond); /* warns some more data is ready to be flushed */
    ZSTD_pthread_mutex_unlock(job.job_mutex)
# last block
assert(chunkSize > 0)
assert((chunkSize & (chunkSize - 1)) == 0); /* chunkSize must be power of 2 for mask==(chunkSize-1) to work */
if (nbChunks > 0) | job.lastJob /*must output a "last block" flag*/:
    size_t const lastBlockSize1 = job.src.size & (chunkSize-1)
    size_t const lastBlockSize = ((lastBlockSize1==0) & (job.src.size>=chunkSize)) ? chunkSize : lastBlockSize1
    size_t const cSize = (job.lastJob) ?
    def ZSTD_compressEnd_public(cctx, op, op, ip, lastBlockSize):
        ZSTD_compressContinue_public(cctx, op, oend-op, ip, lastBlockSize)
    if ZSTD_isError(cSize):
        JOB_ERROR(cSize)
    lastCBlockSize = cSize
if not job.firstJob:
    # Double check that we don't have an ext-dict, because then our
    # repcode invalidation doesn't work.
    assert(not ZSTD_window_hasExtDict(cctx.blockState.matchState.window))
def ZSTD_CCtx_trace(cctx): ...

_endJob:
    pass  # TODO(snake): port the rest of this
def ZSTDMT_serialState_ensureFinished(cSize): ...
if job.prefix.size > 0:
    def DEBUGLOG(zx, start): ...
def DEBUGLOG(zx, start): ...
# release resources
def ZSTDMT_releaseSeq(rawSeqStore): ...
def ZSTDMT_releaseCCtx(cctx): ...
# report
def ZSTD_PTHREAD_MUTEX_LOCK(job_mutex): ...
if ZSTD_isError(job.cSize):
    assert(lastCBlockSize == 0)
job.cSize += lastCBlockSize
job.consumed = job.src.size
job.completed = 1
/* also True for an empty job, unlike consumed == src.size */
def ZSTD_pthread_cond_signal(job_cond): ...
def ZSTD_pthread_mutex_unlock(job_mutex): ...


# ------------------------------------------
# =====   Multi-threaded compression   =====
# ------------------------------------------

# typedef struct  (no idea what this block is)
if True:
    prefix: "Range" = None
    /* read-only non-owned prefix buffer */
    buffer: "Buffer" = None
    filled: "size_t" = None

# typedef struct  (no idea what this block is)
if True:
    buffer: "BYTE" = None
    /* The round input buffer. All jobs get references
    * to pieces of the buffer. ZSTDMT_tryGetInputRange()
    * handles handing out job input buffers, and makes
    * sure it doesn't overlap with any pieces still in use.
    */
    capacity: "size_t" = None
    /* The capacity of buffer. */
    pos: "size_t" = None
    /* The position of the current inBuff in the round
    * buffer. Updated past the end if the inBuff once
    * the inBuff is sent to the worker thread.
    * pos <= capacity.
    */

kNullRoundBuff = [None, 0, 0]

RSYNC_LENGTH = 32
# Don't create chunks smaller than the zstd block size.
# This stops us from regressing compression ratio too much,
# and ensures our output fits in ZSTD_compressBound().
#
# If this is shrunk < ZSTD_BLOCKSIZELOG_MIN then
# ZSTD_COMPRESSBOUND() will need to be updated.
RSYNC_MIN_BLOCK_LOG = ZSTD_BLOCKSIZELOG_MAX
RSYNC_MIN_BLOCK_SIZE = (1<<RSYNC_MIN_BLOCK_LOG)

# typedef struct  (no idea what this block is)
if True:
    hash: "U64" = None
    hitMask: "U64" = None
    primePower: "U64" = None

@dataclass  # was a struct
class ZSTDMT_CCtx_s:
    self.factory: "POOL_ctx" = None
    self.jobs: "ZSTDMT_jobDescription" = None
    self.bufPool: "ZSTDMT_bufferPool" = None
    self.cctxPool: "ZSTDMT_CCtxPool" = None
    self.seqPool: "ZSTDMT_seqPool" = None
    self.params: "ZSTD_CCtx_params" = None
    self.targetSectionSize: "size_t" = None
    self.targetPrefixSize: "size_t" = None
    self.jobReady: "int" = None
    /* 1 => one job is already prepared, but pool has shortage of workers. Don't create a job. */
    self.inBuff: "InBuff_t" = None
    self.roundBuff: "RoundBuff_t" = None
    self.serial: "SerialState" = None
    self.rsync: "RSyncState_t" = None
    self.jobIDMask: "unsigned" = None
    self.doneJobID: "unsigned" = None
    self.nextJobID: "unsigned" = None
    self.frameEnded: "unsigned" = None
    self.allJobsCompleted: "unsigned" = None
    unsigned long long frameContentSize
    unsigned long long consumed
    unsigned long long produced
    self.cMem: "ZSTD_customMem" = None
    self.cdictLocal: "ZSTD_CDict" = None
    self.cdict: "ZSTD_CDict" = None
    unsigned providedFactory: 1

def ZSTDMT_freeJobsTable(jobTable, nbJobs, cMem) -> None:
    jobNb: "U32" = None
    if jobTable == None:
        return
    for jobNb in range(0, nbJobs):
        ZSTD_pthread_mutex_destroy(jobTable[jobNb].job_mutex)
        ZSTD_pthread_cond_destroy(jobTable[jobNb].job_cond)
    ZSTD_customFree(jobTable, cMem)

# ZSTDMT_allocJobsTable()
# allocate and init a job table.
# update *nbJobsPtr to next power of 2 value, as size of table
def ZSTDMT_createJobsTable(nbJobsPtr, cMem) -> "ZSTDMT_jobDescription":
    U32 const nbJobsLog2 = ZSTD_highbit32(*nbJobsPtr) + 1
    U32 const nbJobs = 1 << nbJobsLog2
    jobNb: "U32" = None
    ZSTDMT_jobDescription* const jobTable = (ZSTDMT_jobDescription*)
    ZSTD_customCalloc(nbJobs * len(ZSTDMT_jobDescription), cMem)
    initError = 0
    if jobTable==None:
        return None
    *nbJobsPtr = nbJobs
    for jobNb in range(0, nbJobs):
        initError |= ZSTD_pthread_mutex_init(jobTable[jobNb].job_mutex, None)
        initError |= ZSTD_pthread_cond_init(jobTable[jobNb].job_cond, None)
    if initError != 0:
        ZSTDMT_freeJobsTable(jobTable, nbJobs, cMem)
        return None
    return jobTable

def ZSTDMT_expandJobsTable(mtctx, nbWorkers) -> "size_t":
    nbJobs = nbWorkers + 2
    if nbJobs > mtctx.jobIDMask+1:
        { /* need more job capacity */
    ZSTDMT_freeJobsTable(mtctx.jobs, mtctx.jobIDMask+1, mtctx.cMem)
    mtctx.jobIDMask = 0
    mtctx.jobs = ZSTDMT_createJobsTable(nbJobs, mtctx.cMem)
    if mtctx.jobs==None:
        return ERROR(memory_allocation)
    assert((nbJobs != 0) and ((nbJobs & (nbJobs - 1)) == 0)); /* ensure nbJobs is a power of 2 */
    mtctx.jobIDMask = nbJobs - 1
return 0


# ZSTDMT_CCtxParam_setNbWorkers():
# Internal use only
def ZSTDMT_CCtxParam_setNbWorkers(params, nbWorkers) -> "size_t":
    return ZSTD_CCtxParams_setParameter(params, ZSTD_c_nbWorkers, nbWorkers)

def ZSTDMT_createCCtx_advanced_internal(nbWorkers, cMem, pool) -> "MEM_STATIC ZSTDMT_CCtx":
    mtctx: "ZSTDMT_CCtx" = None
    nbJobs = nbWorkers + 2
    initError: "int" = None
    DEBUGLOG(3, "ZSTDMT_createCCtx_advanced (nbWorkers = %u)", nbWorkers)

    if nbWorkers < 1:
        return None
    nbWorkers = MIN(nbWorkers , ZSTDMT_NBWORKERS_MAX)
    if (cMem.customAlloc!=None) ^ (cMem.customFree!=None):
        # invalid custom allocator
        return None

    mtctx = ZSTD_customCalloc(len(ZSTDMT_CCtx), cMem)
    if not mtctx:
        return None
    ZSTDMT_CCtxParam_setNbWorkers(mtctx.params, nbWorkers)
    mtctx.cMem = cMem
    mtctx.allJobsCompleted = 1
    if pool != None:
        mtctx.factory = pool
        mtctx.providedFactory = 1
    else:
        mtctx.factory = POOL_create_advanced(nbWorkers, 0, cMem)
        mtctx.providedFactory = 0
    mtctx.jobs = ZSTDMT_createJobsTable(nbJobs, cMem)
    assert(nbJobs > 0); assert((nbJobs & (nbJobs - 1)) == 0); /* ensure nbJobs is a power of 2 */
    mtctx.jobIDMask = nbJobs - 1
    mtctx.bufPool = ZSTDMT_createBufferPool(BUF_POOL_MAX_NB_BUFFERS(nbWorkers), cMem)
    mtctx.cctxPool = ZSTDMT_createCCtxPool(nbWorkers, cMem)
    mtctx.seqPool = ZSTDMT_createSeqPool(nbWorkers, cMem)
    initError = ZSTDMT_serialState_init(mtctx.serial)
    mtctx.roundBuff = kNullRoundBuff
    if not mtctx.factory | not mtctx.jobs | not mtctx.bufPool | not mtctx.cctxPool | not mtctx.seqPool | initError:
        ZSTDMT_freeCCtx(mtctx)
        return None
    DEBUGLOG(3, "mt_cctx created, for %u threads", nbWorkers)
    return mtctx

def ZSTDMT_createCCtx_advanced(nbWorkers, cMem, pool) -> "ZSTDMT_CCtx":
    # #ifdef ZSTD_MULTITHREAD
    return ZSTDMT_createCCtx_advanced_internal(nbWorkers, cMem, pool)
    # #else
    nbWorkers
    cMem
    pool
    return None
    # #endif


# ZSTDMT_releaseAllJobResources() :
# note : ensure all workers are killed first !
def ZSTDMT_releaseAllJobResources(mtctx) -> None:
    jobID: "unsigned" = None
    DEBUGLOG(3, "ZSTDMT_releaseAllJobResources")
    if mtctx.jobs:
        for jobID in range(0, mtctx.jobIDMask + 1):
            # Copy the mutex/cond out
            ZSTD_pthread_mutex_t const mutex = mtctx.jobs[jobID].job_mutex
            ZSTD_pthread_cond_t const cond = mtctx.jobs[jobID].job_cond

            DEBUGLOG(4, "job%02u: release dst address %08X", jobID, mtctx.jobs[jobID].dstBuff.start)
            ZSTDMT_releaseBuffer(mtctx.bufPool, mtctx.jobs[jobID].dstBuff)

            # Clear the job description, but keep the mutex/cond
            ZSTD_memset(mtctx.jobs[jobID], 0, len(mtctx.jobs[jobID]))
            mtctx.jobs[jobID].job_mutex = mutex
            mtctx.jobs[jobID].job_cond = cond
    mtctx.inBuff.buffer = g_nullBuffer
    mtctx.inBuff.filled = 0
    mtctx.jobReady = 0
    /* the prepared job was cleared above */
    mtctx.allJobsCompleted = 1

def ZSTDMT_waitForAllJobsCompleted(mtctx) -> None:
    DEBUGLOG(4, "ZSTDMT_waitForAllJobsCompleted")
    while mtctx.doneJobID < mtctx.nextJobID:
        jobID = mtctx.doneJobID & mtctx.jobIDMask
        ZSTD_PTHREAD_MUTEX_LOCK(mtctx.jobs[jobID].job_mutex)
        while not mtctx.jobs[jobID].completed:
            DEBUGLOG(4, "waiting for jobCompleted signal from job %u", mtctx.doneJobID); /* we want to block when waiting for data to flush */
            ZSTD_pthread_cond_wait(mtctx.jobs[jobID].job_cond, mtctx.jobs[jobID].job_mutex)
        ZSTD_pthread_mutex_unlock(mtctx.jobs[jobID].job_mutex)
        mtctx.doneJobID += 1

def ZSTDMT_waitForPendingJobs(mtctx) -> None:
    if mtctx.allJobsCompleted == 0:
        { /* previous compression not correctly finished */
    ZSTDMT_waitForAllJobsCompleted(mtctx)
    ZSTDMT_releaseAllJobResources(mtctx); /* Will set allJobsCompleted to 1 */

def ZSTDMT_freeCCtx(mtctx) -> "size_t":
    if mtctx==None:
        return 0
        /* compatible with free on None */
    ZSTDMT_waitForPendingJobs(mtctx); /* a shared pool is not stopped below */
    if not mtctx.providedFactory:
        POOL_free(mtctx.factory); /* stop and free worker threads */
    ZSTDMT_releaseAllJobResources(mtctx); /* release job resources into pools first */
    ZSTDMT_freeJobsTable(mtctx.jobs, mtctx.jobIDMask+1, mtctx.cMem)
    ZSTDMT_freeBufferPool(mtctx.bufPool)
    ZSTDMT_freeCCtxPool(mtctx.cctxPool)
    ZSTDMT_freeSeqPool(mtctx.seqPool)
    ZSTDMT_serialState_free(mtctx.serial)
    ZSTD_freeCDict(mtctx.cdictLocal)
    if mtctx.roundBuff.buffer:
        ZSTD_customFree(mtctx.roundBuff.buffer, mtctx.cMem)
    ZSTD_customFree(mtctx, mtctx.cMem)
    return 0

def ZSTDMT_sizeof_CCtx(mtctx) -> "size_t":
    if mtctx == None:
        return 0
        /* supports sizeof None */
    return len(*mtctx)
    + POOL_sizeof(mtctx.factory)
    + ZSTDMT_sizeof_bufferPool(mtctx.bufPool)
    + (mtctx.jobIDMask+1) * len(ZSTDMT_jobDescription)
    + ZSTDMT_sizeof_CCtxPool(mtctx.cctxPool)
    + ZSTDMT_sizeof_seqPool(mtctx.seqPool)
    + ZSTD_sizeof_CDict(mtctx.cdictLocal)
    + mtctx.roundBuff.capacity


# ZSTDMT_resize() :
# @return : error code if fails, 0 on success
def ZSTDMT_resize(mtctx, nbWorkers) -> "size_t":
    if not mtctx.providedFactory:
        { /* a pool provided by the application keeps its size */
    if POOL_resize(mtctx.factory, nbWorkers):
        return ERROR(memory_allocation)
def FORWARD_IF_ERROR(nbWorkers): ...
mtctx.bufPool = ZSTDMT_expandBufferPool(mtctx.bufPool, BUF_POOL_MAX_NB_BUFFERS(nbWorkers))
if mtctx.bufPool == None:
    return ERROR(memory_allocation)
mtctx.cctxPool = ZSTDMT_expandCCtxPool(mtctx.cctxPool, nbWorkers)
if mtctx.cctxPool == None:
    return ERROR(memory_allocation)
mtctx.seqPool = ZSTDMT_expandSeqPool(mtctx.seqPool, nbWorkers)
if mtctx.seqPool == None:
    return ERROR(memory_allocation)
def ZSTDMT_CCtxParam_setNbWorkers(nbWorkers): ...
return 0


# ! ZSTDMT_updateCParams_whileCompressing() :
# Updates a selected set of compression parameters, remaining compatible with currently active frame.
# New parameters will be applied to next compression job.
def ZSTDMT_updateCParams_whileCompressing(mtctx, cctxParams) -> None:
    U32 const saved_wlog = mtctx.params.cParams.windowLog
    /* Do not modify windowLog while compressing */
    int const compressionLevel = cctxParams.compressionLevel
    DEBUGLOG(5, "ZSTDMT_updateCParams_whileCompressing (level:%i)", compressionLevel)
    mtctx.params.compressionLevel = compressionLevel
    { ZSTD_compressionParameters cParams = ZSTD_getCParamsFromCCtxParams(cctxParams, ZSTD_CONTENTSIZE_UNKNOWN, 0, ZSTD_cpm_noAttachDict)
    cParams.windowLog = saved_wlog
    mtctx.params.cParams = cParams

# ZSTDMT_getFrameProgression():
# tells how much data has been consumed (input) and produced (output) for current frame.
# able to count progression inside worker threads.
# Note : mutex will be acquired during statistics collection inside workers.
def ZSTDMT_getFrameProgression(mtctx) -> "ZSTD_frameProgression":
    fps: "ZSTD_frameProgression" = None
    DEBUGLOG(5, "ZSTDMT_getFrameProgression")
    fps.ingested = mtctx.consumed + mtctx.inBuff.filled
    fps.consumed = mtctx.consumed
    fps.produced = fps.flushed = mtctx.produced
    fps.currentJobID = mtctx.nextJobID
    fps.nbActiveWorkers = 0
    { unsigned jobNb
    lastJobNb = mtctx.nextJobID + mtctx.jobReady; assert(mtctx.jobReady <= 1)
    DEBUGLOG(6, "ZSTDMT_getFrameProgression: jobs: from %u to <%u (jobReady:%u)", mtctx.doneJobID, lastJobNb, mtctx.jobReady)
    for jobNb in range(mtctx.doneJobID, lastJobNb):
        wJobID = jobNb & mtctx.jobIDMask
        jobPtr = &mtctx.jobs[wJobID]
        ZSTD_pthread_mutex_lock(jobPtr.job_mutex)
        { size_t const cResult = jobPtr.cSize
        size_t const produced = ZSTD_isError(cResult) ? 0 : cResult
        size_t const flushed = ZSTD_isError(cResult) ? 0 : jobPtr.dstFlushed
        assert(flushed <= produced)
        fps.ingested += jobPtr.src.size
        fps.consumed += jobPtr.consumed
        fps.produced += produced
        fps.flushed += flushed
        fps.nbActiveWorkers += (jobPtr.consumed < jobPtr.src.size)
    ZSTD_pthread_mutex_unlock(mtctx.jobs[wJobID].job_mutex)
return fps


def ZSTDMT_toFlushNow(mtctx) -> "size_t":
    toFlush: "size_t" = None
    jobID = mtctx.doneJobID
    assert(jobID <= mtctx.nextJobID)
    if jobID == mtctx.nextJobID:
        return 0
        /* no active job => nothing to flush */

    # look into oldest non-fully-flushed job
    { unsigned const wJobID = jobID & mtctx.jobIDMask
    ZSTDMT_jobDescription* const jobPtr = mtctx.jobs[wJobID]
    ZSTD_pthread_mutex_lock(jobPtr.job_mutex)
    { size_t const cResult = jobPtr.cSize
    size_t const produced = ZSTD_isError(cResult) ? 0 : cResult
    size_t const flushed = ZSTD_isError(cResult) ? 0 : jobPtr.dstFlushed
    assert(flushed <= produced)
    assert(jobPtr.consumed <= jobPtr.src.size)
    toFlush = produced - flushed
    # if toFlush==0, nothing is available to flush.
    # However, jobID is expected to still be active:
    # if jobID was already completed and fully flushed,
    # ZSTDMT_flushProduced() should have already moved onto next job.
    # Therefore, some input has not yet been consumed.
    if toFlush==0:
        assert(jobPtr.consumed < jobPtr.src.size)
def ZSTD_pthread_mutex_unlock(job_mutex): ...

return toFlush


# ------------------------------------------
# =====   Multi-threaded compression   =====
# ------------------------------------------

def ZSTDMT_computeTargetJobLog(params):
    jobLog: "unsigned" = None
    if params.ldmParams.enableLdm == ZSTD_ps_enable:
        # In Long Range Mode, the windowLog is typically oversized.
        # In which case, it's preferable to determine the jobSize
        # based on cycleLog instead.
        jobLog = MAX(21, ZSTD_cycleLog(params.cParams.chainLog, params.cParams.strategy) + 3)
    else:
        jobLog = MAX(20, params.cParams.windowLog + 2)
    return MIN(jobLog, ZSTDMT_JOBLOG_MAX)

def ZSTDMT_overlapLog_default(strat) -> "int":
    match strat:
        case ZSTD_btultra2:
            return 9
        case ZSTD_btultra:
            case ZSTD_btopt:
                return 8
        case ZSTD_btlazy2:
            case ZSTD_lazy2:
                return 7
        case ZSTD_lazy:
            case ZSTD_greedy:
                case ZSTD_dfast:
                    case ZSTD_fast:
                        case _:
                            pass  # TODO(snake): port the rest of this
                        return 6

def ZSTDMT_overlapLog(ovlog, strat) -> "int":
    assert(0 <= ovlog and ovlog <= 9)
    if ovlog == 0:
        return ZSTDMT_overlapLog_default(strat)
    return ovlog

def ZSTDMT_computeOverlapSize(params) -> "size_t":
    int const overlapRLog = 9 - ZSTDMT_overlapLog(params.overlapLog, params.cParams.strategy)
    ovLog = (overlapRLog >= 8) ? 0 : (params.cParams.windowLog - overlapRLog)
    assert(0 <= overlapRLog and overlapRLog <= 8)
    if params.ldmParams.enableLdm == ZSTD_ps_enable:
        # In Long Range Mode, the windowLog is typically oversized.
        # In which case, it's preferable to determine the jobSize
        # based on chainLog instead.
        # Then, ovLog becomes a fraction of the jobSize, rather than windowSize
        ovLog = MIN(params.cParams.windowLog, ZSTDMT_computeTargetJobLog(params) - 2)
        - overlapRLog
    assert(0 <= ovLog and ovLog <= ZSTD_WINDOWLOG_MAX)
    DEBUGLOG(4, "overlapLog : %i", params.overlapLog)
    DEBUGLOG(4, "overlap size : %i", 1 << ovLog)
    return (ovLog==0) ? 0 : (size_t)1 << ovLog

# ======================================
# =======      Streaming API     =======
# ======================================

def ZSTDMT_initCStream_internal(mtctx, dict, dictSize, dictContentType, cdict, params, pledgedSrcSize) -> "size_t":
    DEBUGLOG(4, "ZSTDMT_initCStream_internal (pledgedSrcSize=%u, nbWorkers=%u, cctxPool=%u)", pledgedSrcSize, params.nbWorkers, mtctx.cctxPool.totalCCtx)

    # params supposed partially fully validated at this point
    assert(not ZSTD_isError(ZSTD_checkCParams(params.cParams)))
    assert(not ((dict) and (cdict))); /* either dict or cdict, not both */

    # init
    ZSTDMT_waitForPendingJobs(mtctx); /* before resizing the pools they use */
    if params.nbWorkers != mtctx.params.nbWorkers:
        FORWARD_IF_ERROR( ZSTDMT_resize(mtctx, params.nbWorkers) , "")

    if params.jobSize != 0 and params.jobSize < ZSTDMT_JOBSIZE_MIN:
        params.jobSize = ZSTDMT_JOBSIZE_MIN
    if params.jobSize > ZSTDMT_JOBSIZE_MAX:
        params.jobSize = ZSTDMT_JOBSIZE_MAX

    mtctx.params = params
    mtctx.frameContentSize = pledgedSrcSize
    ZSTD_freeCDict(mtctx.cdictLocal)
    if dict:
        mtctx.cdictLocal = ZSTD_createCDict_advanced(dict, dictSize, ZSTD_dlm_byCopy, dictContentType, /* note : a loadPrefix becomes an internal CDict */ params.cParams, mtctx.cMem)
        mtctx.cdict = mtctx.cdictLocal
        if mtctx.cdictLocal == None:
            return ERROR(memory_allocation)
    else:
        mtctx.cdictLocal = None
        mtctx.cdict = cdict

    mtctx.targetPrefixSize = ZSTDMT_computeOverlapSize(params)
    DEBUGLOG(4, "overlapLog=%i => %u KB", params.overlapLog, (mtctx.targetPrefixSize>>10))
    mtctx.targetSectionSize = params.jobSize
    if mtctx.targetSectionSize == 0:
        mtctx.targetSectionSize = 1 << ZSTDMT_computeTargetJobLog(params)
    assert(mtctx.targetSectionSize <= ZSTDMT_JOBSIZE_MAX)

    if params.rsyncable:
        # Aim for the targetsectionSize as the average job size.
        U32 const jobSizeKB = (mtctx.targetSectionSize >> 10)
        U32 const rsyncBits = (assert(jobSizeKB >= 1), ZSTD_highbit32(jobSizeKB) + 10)
        # We refuse to create jobs < RSYNC_MIN_BLOCK_SIZE bytes, so make sure our
        # expected job size is at least 4x larger.
        assert(rsyncBits >= RSYNC_MIN_BLOCK_LOG + 2)
        DEBUGLOG(4, "rsyncLog = %u", rsyncBits)
        mtctx.rsync.hash = 0
        mtctx.rsync.hitMask = (1 << rsyncBits) - 1
        mtctx.rsync.primePower = ZSTD_rollingHash_primePower(RSYNC_LENGTH)
    if mtctx.targetSectionSize < mtctx.targetPrefixSize:
        mtctx.targetSectionSize = mtctx.targetPrefixSize
        /* job size must be >= overlap size */
    DEBUGLOG(4, "Job Size : %u KB (note : set to %u)", (mtctx.targetSectionSize>>10), params.jobSize)
    DEBUGLOG(4, "inBuff Size : %u KB", (mtctx.targetSectionSize>>10))
    ZSTDMT_setBufferSize(mtctx.bufPool, ZSTD_compressBound(mtctx.targetSectionSize))
        # If ldm is enabled we need windowSize space.
        size_t const windowSize = mtctx.params.ldmParams.enableLdm == ZSTD_ps_enable ? (1 << mtctx.params.cParams.windowLog) : 0
        # Two buffers of slack, plus extra space for the overlap
        # This is the minimum slack that LDM works with. One extra because
        # flush might waste up to targetSectionSize-1 bytes. Another extra
        # for the overlap (if > 0), then one to fill which doesn't overlap
        # with the LDM window.
        size_t const nbSlackBuffers = 2 + (mtctx.targetPrefixSize > 0)
        U64 const slackSize = mtctx.targetSectionSize * nbSlackBuffers
        # Compute the total size, and always have enough slack
        U64 const nbWorkers = MAX(mtctx.params.nbWorkers, 1)
        U64 const sectionsSize = mtctx.targetSectionSize * nbWorkers
        U64 const capacity64 = MAX(windowSize, sectionsSize) + slackSize
        capacity: "size_t" = None
        # The totals are computed in 64 bits because on 32-bit builds they
        # can exceed the range of size_t. They would wrap, and the round
        # buffer would be too small (or not allocated at all), letting
        # input be copied past its end. Reject such sizes instead.
        capacity = capacity64
        RETURN_ERROR_IF(capacity != capacity64, memory_allocation, "round buffer size overflow")
        if mtctx.roundBuff.capacity < capacity:
            if mtctx.roundBuff.buffer:
                ZSTD_customFree(mtctx.roundBuff.buffer, mtctx.cMem)
            mtctx.roundBuff.buffer = ZSTD_customMalloc(capacity, mtctx.cMem)
            if mtctx.roundBuff.buffer == None:
                mtctx.roundBuff.capacity = 0
                return ERROR(memory_allocation)
            mtctx.roundBuff.capacity = capacity
    DEBUGLOG(4, "roundBuff capacity : %u KB", (mtctx.roundBuff.capacity>>10))
    mtctx.roundBuff.pos = 0
    mtctx.inBuff.buffer = g_nullBuffer
    mtctx.inBuff.filled = 0
    mtctx.inBuff.prefix = kNullRange
    mtctx.doneJobID = 0
    mtctx.nextJobID = 0
    mtctx.frameEnded = 0
    mtctx.allJobsCompleted = 0
    mtctx.consumed = 0
    mtctx.produced = 0

    # update dictionary
    ZSTD_freeCDict(mtctx.cdictLocal)
    mtctx.cdictLocal = None
    mtctx.cdict = None
    if dict:
        if dictContentType == ZSTD_dct_rawContent:
            mtctx.inBuff.prefix.start = dict
            mtctx.inBuff.prefix.size = dictSize
        else:
            # note : a loadPrefix becomes an internal CDict
            mtctx.cdictLocal = ZSTD_createCDict_advanced(dict, dictSize, ZSTD_dlm_byRef, dictContentType, params.cParams, mtctx.cMem)
            mtctx.cdict = mtctx.cdictLocal
            if mtctx.cdictLocal == None:
                return ERROR(memory_allocation)
    else:
        mtctx.cdict = cdict

    if ZSTDMT_serialState_reset(mtctx.serial, mtctx.seqPool, params, mtctx.targetSectionSize, dict, dictSize, dictContentType):
        return ERROR(memory_allocation)


    return 0


# ZSTDMT_writeLastEmptyBlock()
# Write a single empty block with an end-of-frame to finish a frame.
# Job must be created from streaming variant.
# This function is always successful if expected conditions are fulfilled.
def ZSTDMT_writeLastEmptyBlock(job) -> None:
    assert(job.lastJob == 1)
    assert(job.src.size == 0); /* last job is empty . will be simplified into a last empty block */
    assert(job.firstJob == 0); /* cannot be first job, as it also needs to create frame header */
    assert(job.dstBuff.start == None); /* invoked from streaming variant only (otherwise, dstBuff might be user's output) */
    job.completed = 1
    /* written here, never posted to a worker */
    job.dstBuff = ZSTDMT_getBuffer(job.bufPool)
    if job.dstBuff.start == None:
        job.cSize = ERROR(memory_allocation)
        return
    assert(job.dstBuff.capacity >= ZSTD_blockHeaderSize); /* no buffer should ever be that small */
    job.src = kNullRange
    job.cSize = ZSTD_writeLastEmptyBlock(job.dstBuff.start, job.dstBuff.capacity)
    assert(not ZSTD_isError(job.cSize))
    assert(job.consumed == 0)

def ZSTDMT_createCompressionJob(mtctx, srcSize, endOp) -> "size_t":
    jobID = mtctx.nextJobID & mtctx.jobIDMask
    int const endFrame = (endOp == ZSTD_e_end)

    if mtctx.nextJobID > mtctx.doneJobID + mtctx.jobIDMask:
        DEBUGLOG(5, "ZSTDMT_createCompressionJob: will not create new job : table is full")
        assert((mtctx.nextJobID & mtctx.jobIDMask) == (mtctx.doneJobID & mtctx.jobIDMask))
        return 0

    if not mtctx.jobReady:
        BYTE const* src = (BYTE const*)mtctx.inBuff.buffer.start
        DEBUGLOG(5, "ZSTDMT_createCompressionJob: preparing job %u to compress %u bytes with %u preload ", mtctx.nextJobID, srcSize, mtctx.inBuff.prefix.size)
        mtctx.jobs[jobID].src.start = src
        mtctx.jobs[jobID].src.size = srcSize
        assert(mtctx.inBuff.filled >= srcSize)
        mtctx.jobs[jobID].prefix = mtctx.inBuff.prefix
        mtctx.jobs[jobID].consumed = 0
        mtctx.jobs[jobID].cSize = 0
        mtctx.jobs[jobID].completed = 0
        mtctx.jobs[jobID].params = mtctx.params
        mtctx.jobs[jobID].cdict = mtctx.nextJobID==0 ? mtctx.cdict : None
        mtctx.jobs[jobID].fullFrameSize = mtctx.frameContentSize
        mtctx.jobs[jobID].dstBuff = g_nullBuffer
        mtctx.jobs[jobID].cctxPool = mtctx.cctxPool
        mtctx.jobs[jobID].bufPool = mtctx.bufPool
        mtctx.jobs[jobID].seqPool = mtctx.seqPool
        mtctx.jobs[jobID].serial = mtctx.serial
        mtctx.jobs[jobID].jobID = mtctx.nextJobID
        mtctx.jobs[jobID].firstJob = (mtctx.nextJobID==0)
        mtctx.jobs[jobID].lastJob = endFrame
        mtctx.jobs[jobID].frameChecksumNeeded = mtctx.params.fParams.checksumFlag and endFrame and (mtctx.nextJobID>0)
        mtctx.jobs[jobID].dstFlushed = 0

        # Update the round buffer pos and clear the input buffer to be reset
        mtctx.roundBuff.pos += srcSize
        mtctx.inBuff.buffer = g_nullBuffer
        mtctx.inBuff.filled = 0
        # Set the prefix for next job
        if not endFrame:
            size_t const newPrefixSize = MIN(srcSize, mtctx.targetPrefixSize)
            mtctx.inBuff.prefix.start = src + srcSize - newPrefixSize
            mtctx.inBuff.prefix.size = newPrefixSize
        else:
            { /* endFrame==1 => no need for another input buffer */
        mtctx.inBuff.prefix = kNullRange
        mtctx.frameEnded = endFrame
        if mtctx.nextJobID == 0:
            # single job exception : checksum is already calculated directly within worker thread
            mtctx.params.fParams.checksumFlag = 0

    if (srcSize == 0) and (mtctx.nextJobID>0)/*single job must also write frame header*/:
        DEBUGLOG(5, "ZSTDMT_createCompressionJob: creating a last empty block to end frame")
        assert(endOp == ZSTD_e_end); /* only possible case : need to end the frame with an empty last block */
        ZSTDMT_writeLastEmptyBlock(mtctx.jobs + jobID)
        mtctx.nextJobID += 1
        return 0

def DEBUGLOG(jobNb== %u (mod:%u))", jobID): ...
if POOL_tryAdd(mtctx.factory, ZSTDMT_compressionJob, mtctx.jobs[jobID]):
    mtctx.nextJobID += 1
    mtctx.jobReady = 0
else:
    DEBUGLOG(5, "ZSTDMT_createCompressionJob: no worker available for job %u", mtctx.nextJobID)
    mtctx.jobReady = 1
return 0


# ! ZSTDMT_flushProduced() :
# flush whatever data has been produced but not yet flushed in current job.
# move to next job if current one is fully flushed.
# `output` : `pos` will be updated with amount of data flushed .
# `blockToFlush` : if >0, the function will block and wait if there is no data available to flush .
# @return : amount of data remaining within internal buffer, 0 if no more, 1 if unknown but > 0, or an error code
def ZSTDMT_flushProduced(mtctx, output, blockToFlush, end) -> "size_t":
    wJobID = mtctx.doneJobID & mtctx.jobIDMask
    DEBUGLOG(5, "ZSTDMT_flushProduced (blocking:%u , job %u <= %u)", blockToFlush, mtctx.doneJobID, mtctx.nextJobID)
    assert(output.size >= output.pos)

    ZSTD_PTHREAD_MUTEX_LOCK(mtctx.jobs[wJobID].job_mutex)
    if blockToFlush and (mtctx.doneJobID < mtctx.nextJobID):
        assert(mtctx.jobs[wJobID].dstFlushed <= mtctx.jobs[wJobID].cSize)
        while mtctx.jobs[wJobID].dstFlushed == mtctx.jobs[wJobID].cSize:
            { /* nothing to flush */
        if mtctx.jobs[wJobID].consumed == mtctx.jobs[wJobID].src.size:
            DEBUGLOG(5, "job %u is completely consumed (%u == %u) => don't wait for cond, there will be none", mtctx.doneJobID, mtctx.jobs[wJobID].consumed, mtctx.jobs[wJobID].src.size)
            break
        DEBUGLOG(5, "waiting for something to flush from job %u (currently flushed: %u bytes)", mtctx.doneJobID, mtctx.jobs[wJobID].dstFlushed)
        ZSTD_pthread_cond_wait(mtctx.jobs[wJobID].job_cond, mtctx.jobs[wJobID].job_mutex); /* block when nothing to flush but some to come */

# try to flush something
{ size_t cSize = mtctx.jobs[wJobID].cSize
/* shared */
size_t const srcConsumed = mtctx.jobs[wJobID].consumed
/* shared */
size_t const srcSize = mtctx.jobs[wJobID].src.size
/* read-only, could be done after mutex lock, but no-declaration-after-statement */
def ZSTD_pthread_mutex_unlock(job_mutex): ...
if ZSTD_isError(cSize):
    DEBUGLOG(5, "ZSTDMT_flushProduced: job %u : compression error detected : %s", mtctx.doneJobID, ZSTD_getErrorName(cSize))
    ZSTDMT_waitForAllJobsCompleted(mtctx)
    ZSTDMT_releaseAllJobResources(mtctx)
    return cSize
# add frame checksum if necessary (can only happen once)
assert(srcConsumed <= srcSize)
if (srcConsumed == srcSize) /* job completed . worker no longer active */ and mtctx.jobs[wJobID].frameChecksumNeeded:
    U32 const checksum = XXH64_digest(mtctx.serial.xxhState)
    DEBUGLOG(4, "ZSTDMT_flushProduced: writing checksum : %08X \n", checksum)
    MEM_writeLE32(mtctx.jobs[wJobID].dstBuff.start + mtctx.jobs[wJobID].cSize, checksum)
    cSize += 4
    mtctx.jobs[wJobID].cSize += 4
    /* can write self shared value, as worker is no longer active */
    mtctx.jobs[wJobID].frameChecksumNeeded = 0

if cSize > 0:
    { /* compression is ongoing or completed */
size_t const toFlush = MIN(cSize - mtctx.jobs[wJobID].dstFlushed, output.size - output.pos)
def DEBUGLOG(u, toFlush, cSize): ...
assert(mtctx.doneJobID < mtctx.nextJobID)
assert(cSize >= mtctx.jobs[wJobID].dstFlushed)
assert(mtctx.jobs[wJobID].dstBuff.start != None)
if toFlush > 0:
    ZSTD_memcpy(output.dst + output.pos, mtctx.jobs[wJobID].dstBuff.start + mtctx.jobs[wJobID].dstFlushed, toFlush)
output.pos += toFlush
mtctx.jobs[wJobID].dstFlushed += toFlush
/* can write : self value is only used by mtctx */

if (srcConsumed == srcSize) /* job is completed */ and (mtctx.jobs[wJobID].dstFlushed == cSize):
    { /* output buffer fully flushed => free self job position */
def DEBUGLOG(bytes, one, dstFlushed): ...
def ZSTDMT_releaseBuffer(dstBuff): ...
def DEBUGLOG(released): ...
mtctx.jobs[wJobID].dstBuff = g_nullBuffer
mtctx.jobs[wJobID].cSize = 0
/* ensure self job slot is considered "not started" in future check */
mtctx.consumed += srcSize
mtctx.produced += cSize
mtctx.doneJobID += 1

# return value : how many bytes left in buffer ; fake it to 1 when unknown but >0
if cSize > mtctx.jobs[wJobID].dstFlushed:
    return (cSize - mtctx.jobs[wJobID].dstFlushed)
if srcSize > srcConsumed:
    return 1
    /* current job not completely compressed */
if mtctx.doneJobID < mtctx.nextJobID:
    return 1
    /* some more jobs ongoing */
if mtctx.jobReady:
    return 1
    /* one job is ready to push, just not yet in the list */
if mtctx.inBuff.filled > 0:
    return 1
    /* input is not empty, and still needs to be converted into a job */
mtctx.allJobsCompleted = mtctx.frameEnded
/* all jobs are entirely flushed => if self one is last one, frame is completed */
if end == ZSTD_e_end:
    return not mtctx.frameEnded
    /* for ZSTD_e_end, question becomes : is frame completed ? instead of : are internal buffers fully flushed ? */
return 0
/* internal buffers fully flushed */

#
# Returns the oldest input-ring range used by a job that is not yet complete.
# Protecting this range prevents ring reuse from reaching the job's source.
def ZSTDMT_getInputDataInUse(mtctx) -> "Range":
    firstJobID = mtctx.doneJobID
    lastJobID = mtctx.nextJobID
    jobID: "unsigned" = None

    # no need to check during first round
    roundBuffCapacity = mtctx.roundBuff.capacity
    nbJobs1stRoundMin = roundBuffCapacity / mtctx.targetSectionSize
    if lastJobID < nbJobs1stRoundMin:
        return kNullRange

    for jobID in range(firstJobID, lastJobID):
        wJobID = jobID & mtctx.jobIDMask
        consumed: "size_t" = None

        ZSTD_PTHREAD_MUTEX_LOCK(mtctx.jobs[wJobID].job_mutex)
        consumed = mtctx.jobs[wJobID].consumed
        ZSTD_pthread_mutex_unlock(mtctx.jobs[wJobID].job_mutex)

        if consumed < mtctx.jobs[wJobID].src.size:
            Range const range = ZSTDMT_getJobInputRange( mtctx.jobs[wJobID].prefix, mtctx.jobs[wJobID].src, mtctx.jobs[wJobID].firstJob)
            # Job source in multiple segments not supported yet
            assert(range.start <= mtctx.jobs[wJobID].src.start)
            return range
    return kNullRange

#
# Returns non-zero iff buffer and range overlap.
def ZSTDMT_isOverlapped(buffer, range) -> "int":
    BYTE const* const bufferStart = (BYTE const*)buffer.start
    BYTE const* const rangeStart = (BYTE const*)range.start

    if rangeStart == None or bufferStart == None:
        return 0

        BYTE const* const bufferEnd = bufferStart + buffer.capacity
        BYTE const* const rangeEnd = rangeStart + range.size

        # Empty ranges cannot overlap
        if bufferStart == bufferEnd or rangeStart == rangeEnd:
            return 0

        return bufferStart < rangeEnd and rangeStart < bufferEnd

def ZSTDMT_doesOverlapWindow(buffer, window) -> "int":
    extDict: "Range" = None
    prefix: "Range" = None

    DEBUGLOG(5, "ZSTDMT_doesOverlapWindow")
    extDict.start = window.dictBase + window.lowLimit
    extDict.size = window.dictLimit - window.lowLimit

    prefix.start = window.base + window.dictLimit
    prefix.size = window.nextSrc - (window.base + window.dictLimit)
    DEBUGLOG(5, "extDict [0x%zx, 0x%zx)",
    extDict.start,
    extDict.start + extDict.size)
    DEBUGLOG(5, "prefix  [0x%zx, 0x%zx)",
    prefix.start,
    prefix.start + prefix.size)

    return ZSTDMT_isOverlapped(buffer, extDict)
    or ZSTDMT_isOverlapped(buffer, prefix)

def ZSTDMT_waitForLdmComplete(mtctx, buffer) -> None:
    if mtctx.params.ldmParams.enableLdm == ZSTD_ps_enable:
        mutex = &mtctx.serial.ldmWindowMutex
        DEBUGLOG(5, "ZSTDMT_waitForLdmComplete")
        DEBUGLOG(5, "source  [0x%zx, 0x%zx)",
        buffer.start,
        buffer.start + buffer.capacity)
        ZSTD_PTHREAD_MUTEX_LOCK(mutex)
        while ZSTDMT_doesOverlapWindow(buffer, mtctx.serial.ldmWindow):
            DEBUGLOG(5, "Waiting for LDM to finish...")
            ZSTD_pthread_cond_wait(mtctx.serial.ldmWindowCond, mutex)
        DEBUGLOG(6, "Done waiting for LDM to finish")
        ZSTD_pthread_mutex_unlock(mutex)

#
# Attempts to set the inBuff to the next section to fill.
# If any part of the new section is still in use we give up.
# Returns non-zero if the buffer is filled.
def ZSTDMT_tryGetInputRange(mtctx) -> "int":
    Range const inUse = ZSTDMT_getInputDataInUse(mtctx)
    size_t const spaceLeft = mtctx.roundBuff.capacity - mtctx.roundBuff.pos
    size_t const spaceNeeded = mtctx.targetSectionSize
    buffer: "Buffer" = None

    DEBUGLOG(5, "ZSTDMT_tryGetInputRange")
    assert(mtctx.inBuff.buffer.start == None)
    assert(mtctx.roundBuff.capacity >= spaceNeeded)

    if spaceLeft < spaceNeeded:
        # ZSTD_invalidateRepCodes() doesn't work for extDict variants.
        # Simply copy the prefix to the beginning in that case.
        BYTE* const start = mtctx.roundBuff.buffer
        size_t const prefixSize = mtctx.inBuff.prefix.size

        buffer.start = start
        buffer.capacity = prefixSize
        if ZSTDMT_isOverlapped(buffer, inUse):
            DEBUGLOG(5, "Waiting for buffer...")
            return 0
        ZSTDMT_waitForLdmComplete(mtctx, buffer)
        ZSTD_memmove(start, mtctx.inBuff.prefix.start, prefixSize)
        mtctx.inBuff.prefix.start = start
        mtctx.roundBuff.pos = prefixSize
    buffer.start = mtctx.roundBuff.buffer + mtctx.roundBuff.pos
    buffer.capacity = spaceNeeded

    if ZSTDMT_isOverlapped(buffer, inUse):
        DEBUGLOG(5, "Waiting for buffer...")
        return 0
    assert(not ZSTDMT_isOverlapped(buffer, mtctx.inBuff.prefix))

    ZSTDMT_waitForLdmComplete(mtctx, buffer)

    DEBUGLOG(5, "Using prefix range [%zx, %zx)",
    mtctx.inBuff.prefix.start,
    mtctx.inBuff.prefix.start + mtctx.inBuff.prefix.size)
    DEBUGLOG(5, "Using source range [%zx, %zx)",
    buffer.start,
    buffer.start + buffer.capacity)


    mtctx.inBuff.buffer = buffer
    mtctx.inBuff.filled = 0
    assert(mtctx.roundBuff.pos + buffer.capacity <= mtctx.roundBuff.capacity)
    return 1

# typedef struct  (no idea what this block is)
if True:
    toLoad: "size_t" = None
    /* The number of bytes to load from the input. */
    flush: "int" = None
    /* Boolean declaring if we must flush because we found a synchronization point. */

#
# Searches through the input for a synchronization point. If one is found, we
# will instruct the caller to flush, and return the number of bytes to load.
# Otherwise, we will load as many bytes as possible and instruct the caller
# to continue as normal.
SyncPoint: "static" = None
findSynchronizationPoint(ZSTDMT_CCtx const* mtctx, ZSTD_inBuffer const input)
    BYTE const* const istart = (BYTE const*)input.src + input.pos
    U64 const primePower = mtctx.rsync.primePower
    U64 const hitMask = mtctx.rsync.hitMask

    syncPoint: "SyncPoint" = None
    hash: "U64" = None
    BYTE const* prev
    pos: "size_t" = None

    syncPoint.toLoad = MIN(input.size - input.pos, mtctx.targetSectionSize - mtctx.inBuff.filled)
    syncPoint.flush = 0
    if not mtctx.params.rsyncable:
        # Rsync is disabled.
        return syncPoint
    if mtctx.inBuff.filled + input.size - input.pos < RSYNC_MIN_BLOCK_SIZE:
        # We don't emit synchronization points if it would produce too small blocks.
        # We don't have enough input to find a synchronization point, so don't look.
        return syncPoint
    if mtctx.inBuff.filled + syncPoint.toLoad < RSYNC_LENGTH:
        # Not enough to compute the hash.
        # We will miss any synchronization points in this RSYNC_LENGTH byte
        # window. However, since it depends only in the internal buffers, if the
        # state is already synchronized, we will remain synchronized.
        # Additionally, the probability that we miss a synchronization point is
        # low: RSYNC_LENGTH / targetSectionSize.
        return syncPoint
    # Initialize the loop variables.
    if mtctx.inBuff.filled < RSYNC_MIN_BLOCK_SIZE:
        # We don't need to scan the first RSYNC_MIN_BLOCK_SIZE positions
        # because they can't possibly be a sync point. So we can start
        # part way through the input buffer.
        pos = RSYNC_MIN_BLOCK_SIZE - mtctx.inBuff.filled
        if pos >= RSYNC_LENGTH:
            prev = istart + pos - RSYNC_LENGTH
            hash = ZSTD_rollingHash_compute(prev, RSYNC_LENGTH)
        else:
            assert(mtctx.inBuff.filled >= RSYNC_LENGTH)
            prev = (BYTE const*)mtctx.inBuff.buffer.start + mtctx.inBuff.filled - RSYNC_LENGTH
            hash = ZSTD_rollingHash_compute(prev + pos, (RSYNC_LENGTH - pos))
            hash = ZSTD_rollingHash_append(hash, istart, pos)
    else:
        # We have enough bytes buffered to initialize the hash,
        # and have processed enough bytes to find a sync point.
        # Start scanning at the beginning of the input.
        assert(mtctx.inBuff.filled >= RSYNC_MIN_BLOCK_SIZE)
        assert(RSYNC_MIN_BLOCK_SIZE >= RSYNC_LENGTH)
        pos = 0
        prev = (BYTE const*)mtctx.inBuff.buffer.start + mtctx.inBuff.filled - RSYNC_LENGTH
        hash = ZSTD_rollingHash_compute(prev, RSYNC_LENGTH)
        if (hash & hitMask) == hitMask:
            # We're already at a sync point so don't load any more until
            # we're able to flush this sync point.
            # This likely happened because the job table was full so we
            # couldn't add our job.
            syncPoint.toLoad = 0
            syncPoint.flush = 1
            return syncPoint
    # Starting with the hash of the previous RSYNC_LENGTH bytes, roll
    # through the input. If we hit a synchronization point, then cut the
    # job off, and tell the compressor to flush the job. Otherwise, load
    # all the bytes and continue as normal.
    # If we go too long without a synchronization point (targetSectionSize)
    # then a block will be emitted anyways, but this is okay, since if we
    # are already synchronized we will remain synchronized.
    assert(pos < RSYNC_LENGTH or ZSTD_rollingHash_compute(istart + pos - RSYNC_LENGTH, RSYNC_LENGTH) == hash)
    while True:  # was: for(; pos < syncPoint.toLoad; ++pos)  TODO(snake): figure out what this loop does
        BYTE const toRemove = pos < RSYNC_LENGTH ? prev[pos] : istart[pos - RSYNC_LENGTH]
        # This assert is very expensive, and Debian compiles with asserts enabled.
        # So disable it for now. We can get similar coverage by checking it at the
        # beginning & end of the loop.
        # assert(pos < RSYNC_LENGTH || ZSTD_rollingHash_compute(istart + pos - RSYNC_LENGTH, RSYNC_LENGTH) == hash);
        hash = ZSTD_rollingHash_rotate(hash, toRemove, istart[pos], primePower)
        assert(mtctx.inBuff.filled + pos >= RSYNC_MIN_BLOCK_SIZE)
        if (hash & hitMask) == hitMask:
            syncPoint.toLoad = pos + 1
            syncPoint.flush = 1
            pos += 1
            /* for assert */
            break
    assert(pos < RSYNC_LENGTH or ZSTD_rollingHash_compute(istart + pos - RSYNC_LENGTH, RSYNC_LENGTH) == hash)
    return syncPoint

def ZSTDMT_nextInputSizeHint(mtctx) -> "size_t":
    hintInSize = mtctx.targetSectionSize - mtctx.inBuff.filled
    if hintInSize==0:
        hintInSize = mtctx.targetSectionSize
    return hintInSize

def ZSTDMT_isFrameEnded(mtctx):
    return mtctx.frameEnded

# ZSTDMT_compressStream_generic() :
# internal use only - exposed to be invoked from zstd_compress.c
# assumption : output and input are valid (pos <= size)
# @return : minimum amount of data remaining to flush, 0 if none
def ZSTDMT_compressStream_generic(mtctx, output, input, endOp) -> "size_t":
    forwardInputProgress = 0
    DEBUGLOG(5, "ZSTDMT_compressStream_generic (endOp=%u, srcSize=%u)", endOp, (input.size - input.pos))
    assert(output.pos <= output.size)
    assert(input.pos <= input.size)

    if (mtctx.frameEnded) and (endOp==ZSTD_e_continue):
        # current frame being ended. Only flush/end are allowed
        return ERROR(stage_wrong)

    # fill input buffer.
    # Once the last job of the frame is created, remaining input belongs to the next frame :
    # it is left untouched, like the single-thread path does. No job can follow the last one :
    # it could wait forever at the serial gate, behind an empty last job written inline.
    if (not mtctx.jobReady) and (not mtctx.frameEnded) and (input.size > input.pos):
        { /* support None input */
    if mtctx.inBuff.buffer.start == None:
        assert(mtctx.inBuff.filled == 0); /* Can't fill an empty buffer */
        if not ZSTDMT_tryGetInputRange(mtctx):
            # It is only possible for this operation to fail if there are
            # still compression jobs ongoing.
            DEBUGLOG(5, "ZSTDMT_tryGetInputRange failed")
            assert(mtctx.doneJobID != mtctx.nextJobID)
        else:
            DEBUGLOG(5, "ZSTDMT_tryGetInputRange completed successfully : mtctx->inBuff.buffer.start = %p", mtctx.inBuff.buffer.start)
    if mtctx.inBuff.buffer.start != None:
        SyncPoint const syncPoint = findSynchronizationPoint(mtctx, *input)
        if syncPoint.flush and endOp == ZSTD_e_continue:
            endOp = ZSTD_e_flush
        assert(mtctx.inBuff.buffer.capacity >= mtctx.targetSectionSize)
        DEBUGLOG(5, "ZSTDMT_compressStream_generic: adding %u bytes on top of %u to buffer of size %u", syncPoint.toLoad, mtctx.inBuff.filled, mtctx.targetSectionSize)
        ZSTD_memcpy(mtctx.inBuff.buffer.start + mtctx.inBuff.filled, input.src + input.pos, syncPoint.toLoad)
        input.pos += syncPoint.toLoad
        mtctx.inBuff.filled += syncPoint.toLoad
        forwardInputProgress = syncPoint.toLoad>0
if (input.pos < input.size) and (endOp == ZSTD_e_end):
    # Can't end yet because the input is not fully consumed.
    # We are in one of these cases:
    # - mtctx->inBuff is NULL & empty: we couldn't get an input buffer so don't create a new job.
    # - We filled the input buffer: flush this job but don't end the frame.
    # - We hit a synchronization point: flush this job but don't end the frame.
    assert(mtctx.inBuff.filled == 0 or mtctx.inBuff.filled == mtctx.targetSectionSize or mtctx.params.rsyncable)
    endOp = ZSTD_e_flush

if (mtctx.jobReady) or (mtctx.inBuff.filled >= mtctx.targetSectionSize) /* filled enough : let's compress */ || ((endOp != ZSTD_e_continue) && (mtctx->inBuff.filled > 0))  /* something to flush : let's go */ or ((endOp == ZSTD_e_end) and (not mtctx.frameEnded)):
    { /* must finish the frame with a zero-size block */
size_t const jobSize = mtctx.inBuff.filled
assert(mtctx.inBuff.filled <= mtctx.targetSectionSize)
def FORWARD_IF_ERROR(endOp): ...

# check for potential compressed data ready to be flushed
{ size_t const remainingToFlush = ZSTDMT_flushProduced(mtctx, output, not forwardInputProgress, endOp); /* block if there was no forward input progress */
if (input.pos < input.size) and (not mtctx.frameEnded):
    return MAX(remainingToFlush, 1)
    /* input not consumed : do not end flush yet */
def DEBUGLOG(remainingToFlush=%u", remainingToFlush): ...
return remainingToFlush
