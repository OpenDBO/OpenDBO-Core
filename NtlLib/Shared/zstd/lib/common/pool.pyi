# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/pool.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/pool.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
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

# #ifndef POOL_H  (preprocessor? i barely know her)
POOL_H = True


from zstd_deps import *  # noqa: F403 (it is fine)
ZSTD_STATIC_LINKING_ONLY = /* ZSTD_customMem */
from ...zstd import *  # noqa: F403 (it is fine)

POOL_ctx = struct POOL_ctx_s

# ! POOL_create() :
# Create a thread pool with at most `numThreads` threads.
# `numThreads` must be at least 1.
# The maximum number of queued jobs before blocking is `queueSize`.
# @return : POOL_ctx pointer on success, else NULL.
def POOL_create(numThreads, queueSize) -> "POOL_ctx": ...

def POOL_create_advanced(numThreads, queueSize, customMem) -> "POOL_ctx": ...

# ! POOL_free() :
# Free a thread pool returned by POOL_create().
def POOL_free(ctx) -> None: ...


# ! POOL_joinJobs() :
# Waits for all queued jobs to finish executing.
def POOL_joinJobs(ctx) -> None: ...

# ! POOL_resize() :
# Expands or shrinks pool's number of threads.
# This is more efficient than releasing + creating a new context,
# since it tries to preserve and reuse existing threads.
# `numThreads` must be at least 1.
# @return : 0 when resize was successful,
# !0 (typically 1) if there is an error.
# note : only numThreads can be resized, queueSize remains unchanged.
def POOL_resize(ctx, numThreads) -> "int": ...

# ! POOL_sizeof() :
# @return threadpool memory usage
# note : compatible with NULL (returns 0 in this case)
def POOL_sizeof(ctx) -> "size_t": ...

# ! POOL_function :
# The function type that can be added to a thread pool.
# typedef void (*POOL_function)(void*)

# ! POOL_add() :
# Add the job `function(opaque)` to the thread pool. `ctx` must be valid.
# Possibly blocks until there is room in the queue.
# Note : The function may be executed asynchronously,
# therefore, `opaque` must live until function has been completed.
def POOL_add(ctx, function, opaque) -> None: ...


# ! POOL_tryAdd() :
# Add the job `function(opaque)` to thread pool _if_ a queue slot is available.
# Returns immediately even if not (does not block).
# @return : 1 if successful, 0 if not.
def POOL_tryAdd(ctx, function, opaque) -> "int": ...

# #endif
