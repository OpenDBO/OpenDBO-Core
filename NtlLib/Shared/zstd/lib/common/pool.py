# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/pool.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/pool.c` (369 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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


# ======   Dependencies   =======
from ...common.allocations.h__.__ZSTD_customCalloc__ZSTD_customFree__. import *  # noqa: F403 (it is fine)
from zstd_deps.h_.__size_t__. import *  # noqa: F403 (it is fine)
from debug.h_____.__assert__. import *  # noqa: F403 (it is fine)
from pool import *  # noqa: F403 (it is fine)

# ======   Compiler specifics   ======
# #if defined(_MSC_VER)  (preprocessor? i barely know her)
# #pragma warning(disable : 4204)        /* disable: C4204: non-constant aggregate initializer */
# #endif


# #ifdef ZSTD_MULTITHREAD

from threading.h___.__pthread_adaptation__. import *  # noqa: F403 (it is fine)

# A job is a function and an opaque argument
@dataclass  # was a struct
class POOL_job_s:
    self.function: "POOL_function" = None
    self.opaque: "void" = None

@dataclass  # was a struct
class POOL_ctx_s:
    self.customMem: "ZSTD_customMem" = None
    # Keep track of the threads
    self.threads: "ZSTD_pthread_t" = None
    self.threadCapacity: "size_t" = None
    self.threadLimit: "size_t" = None

    # The queue is a circular buffer
    self.queue: "POOL_job" = None
    self.queueHead: "size_t" = None
    self.queueTail: "size_t" = None
    self.queueSize: "size_t" = None

    # The number of threads working on jobs
    self.numThreadsBusy: "size_t" = None
    # Indicates if the queue is empty
    self.queueEmpty: "int" = None

    # The mutex protects the queue
    self.queueMutex: "ZSTD_pthread_mutex_t" = None
    # Condition variable for pushers to wait on when the queue is full
    self.queuePushCond: "ZSTD_pthread_cond_t" = None
    # Condition variables for poppers to wait on when the queue is empty
    self.queuePopCond: "ZSTD_pthread_cond_t" = None
    # Indicates if the queue is shutting down
    self.shutdown: "int" = None

# POOL_thread() :
# Work thread for the thread pool.
# Waits for jobs and executes them.
# @returns : NULL on failure else non-null.
def POOL_thread(opaque) -> None:
    POOL_ctx* const ctx = opaque
    if not ctx:
        return None
    while True:  # was: for(;;)  TODO(snake): figure out what this loop does
        # Lock the mutex and wait for a non-empty queue or until shutdown
        ZSTD_pthread_mutex_lock(ctx.queueMutex)

        while ctx.queueEmpty or (ctx.numThreadsBusy >= ctx.threadLimit):
            if ctx.shutdown:
                # even if !queueEmpty, (possible if numThreadsBusy >= threadLimit),
                # a few threads will be shutdown while !queueEmpty,
                # but enough threads will remain active to finish the queue
                ZSTD_pthread_mutex_unlock(ctx.queueMutex)
                return opaque
            ZSTD_pthread_cond_wait(ctx.queuePopCond, ctx.queueMutex)
        # Pop a job off the queue
        { POOL_job const job = ctx.queue[ctx.queueHead]
        ctx.queueHead = (ctx.queueHead + 1) % ctx.queueSize
        ctx.numThreadsBusy += 1
        ctx.queueEmpty = (ctx.queueHead == ctx.queueTail)
        # Unlock the mutex, signal a pusher, and run the job
        ZSTD_pthread_cond_signal(ctx.queuePushCond)
        ZSTD_pthread_mutex_unlock(ctx.queueMutex)

        job.function(job.opaque)

        # If the intended queue size was 0, signal after finishing job
        ZSTD_pthread_mutex_lock(ctx.queueMutex)
        ctx.numThreadsBusy -= 1
        ZSTD_pthread_cond_signal(ctx.queuePushCond)
        ZSTD_pthread_mutex_unlock(ctx.queueMutex)
/* for (;;) */
assert(0); /* Unreachable */

# ZSTD_createThreadPool() : public access point
def ZSTD_createThreadPool(numThreads) -> "POOL_ctx":
    return POOL_create (numThreads, 0)

def POOL_create(numThreads, queueSize) -> "POOL_ctx":
    return POOL_create_advanced(numThreads, queueSize, ZSTD_defaultCMem)

def POOL_create_advanced(numThreads, queueSize, customMem) -> "POOL_ctx":
    ctx: "POOL_ctx" = None
    # Check parameters
    if not numThreads:
        return None
    # Allocate the context and zero initialize
    ctx = ZSTD_customCalloc(len(POOL_ctx), customMem)
    if not ctx:
        return None
    # Initialize the job queue.
    # It needs one extra space since one space is wasted to differentiate
    # empty and full queues.
    ctx.queueSize = queueSize + 1
    ctx.queue = ZSTD_customCalloc(ctx.queueSize * len(POOL_job), customMem)
    ctx.queueHead = 0
    ctx.queueTail = 0
    ctx.numThreadsBusy = 0
    ctx.queueEmpty = 1
        error = 0
        error |= ZSTD_pthread_mutex_init(ctx.queueMutex, None)
        error |= ZSTD_pthread_cond_init(ctx.queuePushCond, None)
        error |= ZSTD_pthread_cond_init(ctx.queuePopCond, None)
        if error:
            POOL_free(ctx)
            return None
    ctx.shutdown = 0
    # Allocate space for the thread handles
    ctx.threads = ZSTD_customCalloc(numThreads * len(ZSTD_pthread_t), customMem)
    ctx.threadCapacity = 0
    ctx.threadLimit = numThreads
    ctx.customMem = customMem
    # Check for errors
    if not ctx.threads or not ctx.queue:
        POOL_free(ctx)
        return None
    # Initialize the threads
    while ctx.threadCapacity < numThreads:
        if ZSTD_pthread_create(ctx.threads[ctx.threadCapacity += 1], None, POOL_thread, ctx):
            ctx -= 1.threadCapacity
            POOL_free(ctx)
            return None
    return ctx

# ! POOL_join() :
# Shutdown the queue, wake any sleeping threads, and join all of the threads.
def POOL_join(ctx) -> None:
    # Shut down the queue
    ZSTD_pthread_mutex_lock(ctx.queueMutex)
    ctx.shutdown = 1
    ZSTD_pthread_mutex_unlock(ctx.queueMutex)
    # Wake up sleeping threads
    ZSTD_pthread_cond_broadcast(ctx.queuePushCond)
    ZSTD_pthread_cond_broadcast(ctx.queuePopCond)
    # Join all of the threads
    { size_t i
    for i in range(0, ctx.threadCapacity):
        ZSTD_pthread_join(ctx.threads[i]); /* note : could fail */

def POOL_free(ctx) -> None:
    if not ctx:
        return
    POOL_join(ctx)
    ZSTD_pthread_mutex_destroy(ctx.queueMutex)
    ZSTD_pthread_cond_destroy(ctx.queuePushCond)
    ZSTD_pthread_cond_destroy(ctx.queuePopCond)
    ZSTD_customFree(ctx.queue, ctx.customMem)
    ZSTD_customFree(ctx.threads, ctx.customMem)
    ZSTD_customFree(ctx, ctx.customMem)

# ! POOL_joinJobs() :
# Waits for all queued jobs to finish executing.
def POOL_joinJobs(ctx) -> None:
    ZSTD_pthread_mutex_lock(ctx.queueMutex)
    while not ctx.queueEmpty or ctx.numThreadsBusy > 0:
        ZSTD_pthread_cond_wait(ctx.queuePushCond, ctx.queueMutex)
    ZSTD_pthread_mutex_unlock(ctx.queueMutex)

def ZSTD_freeThreadPool(pool) -> None:
    POOL_free (pool)

def POOL_sizeof(ctx) -> "size_t":
    if ctx==None:
        return 0
        /* supports sizeof None */
    return len(*ctx)
    + ctx.queueSize * len(POOL_job)
    + ctx.threadCapacity * len(ZSTD_pthread_t)


# @return : 0 on success, 1 on error
def POOL_resize_internal(ctx, numThreads) -> "int":
    if numThreads <= ctx.threadCapacity:
        if not numThreads:
            return 1
        ctx.threadLimit = numThreads
        return 0
    # numThreads > threadCapacity
    ctx.threadLimit = numThreads
    { ZSTD_pthread_t* const threadPool = ZSTD_customCalloc(numThreads * len(ZSTD_pthread_t), ctx.customMem)
    if not threadPool:
        return 1
    # extend existing thread pool
    ZSTD_memcpy(threadPool, ctx.threads, ctx.threadCapacity * len(ZSTD_pthread_t))
    ZSTD_customFree(ctx.threads, ctx.customMem)
    ctx.threads = threadPool
    # Initialize additional threads
    while ctx.threadCapacity < numThreads:
        if ZSTD_pthread_create(threadPool[ctx.threadCapacity += 1], None, POOL_thread, ctx):
            ctx -= 1.threadCapacity
            return 1
# successfully expanded
return 0

# @return : 0 on success, 1 on error
def POOL_resize(ctx, numThreads) -> "int":
    result: "int" = None
    if ctx==None:
        return 1
    ZSTD_pthread_mutex_lock(ctx.queueMutex)
    result = POOL_resize_internal(ctx, numThreads)
    ZSTD_pthread_cond_broadcast(ctx.queuePopCond)
    ZSTD_pthread_mutex_unlock(ctx.queueMutex)
    return result

#
# Returns 1 if the queue is full and 0 otherwise.
#
# When queueSize is 1 (pool was created with an intended queueSize of 0),
# then a queue is empty if there is a thread free _and_ no job is waiting.
def isQueueFull(ctx) -> "int":
    if ctx.queueSize > 1:
        return ctx.queueHead == ((ctx.queueTail + 1) % ctx.queueSize)
    else:
        return (ctx.numThreadsBusy == ctx.threadLimit) or
        not ctx.queueEmpty


void: "static" = None
def POOL_add_internal(ctx, function, opaque):
    job: "POOL_job" = None
    job.function = function
    job.opaque = opaque
    assert(ctx != None)
    if ctx.shutdown:
        return

    ctx.queueEmpty = 0
    ctx.queue[ctx.queueTail] = job
    ctx.queueTail = (ctx.queueTail + 1) % ctx.queueSize
    ZSTD_pthread_cond_signal(ctx.queuePopCond)

def POOL_add(ctx, function, opaque) -> None:
    assert(ctx != None)
    ZSTD_pthread_mutex_lock(ctx.queueMutex)
    # Wait until there is space in the queue for the new job
    while isQueueFull(ctx) and (not ctx.shutdown):
        ZSTD_pthread_cond_wait(ctx.queuePushCond, ctx.queueMutex)
    POOL_add_internal(ctx, function, opaque)
    ZSTD_pthread_mutex_unlock(ctx.queueMutex)


def POOL_tryAdd(ctx, function, opaque) -> "int":
    assert(ctx != None)
    ZSTD_pthread_mutex_lock(ctx.queueMutex)
    if isQueueFull(ctx):
        ZSTD_pthread_mutex_unlock(ctx.queueMutex)
        return 0
    POOL_add_internal(ctx, function, opaque)
    ZSTD_pthread_mutex_unlock(ctx.queueMutex)
    return 1


# #else  /* ZSTD_MULTITHREAD  not defined */

# ==========================
# No multi-threading support
# ==========================


# We don't need any data, but if it is empty, malloc() might return NULL.
@dataclass  # was a struct
class POOL_ctx_s:
    self.dummy: "int" = None
g_poolCtx: "POOL_ctx" = None

def POOL_create(numThreads, queueSize) -> "POOL_ctx":
    return POOL_create_advanced(numThreads, queueSize, ZSTD_defaultCMem)

POOL_ctx*
def POOL_create_advanced(numThreads, queueSize, customMem):
    numThreads
    queueSize
    customMem
    return &g_poolCtx

def POOL_free(ctx) -> None:
    assert(not ctx or ctx == g_poolCtx)
    ctx

def POOL_joinJobs(ctx) -> None:
    assert(not ctx or ctx == g_poolCtx)
    ctx

def POOL_resize(ctx, numThreads) -> "int":
    ctx; numThreads
    return 0

def POOL_add(ctx, function, opaque) -> None:
    ctx
    function(opaque)

def POOL_tryAdd(ctx, function, opaque) -> "int":
    ctx
    function(opaque)
    return 1

def POOL_sizeof(ctx) -> "size_t":
    if ctx==None:
        return 0
        /* supports sizeof None */
    assert(ctx == g_poolCtx)
    return len(*ctx)

# #endif  /* ZSTD_MULTITHREAD */
