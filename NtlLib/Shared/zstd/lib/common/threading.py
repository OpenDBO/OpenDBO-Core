# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/threading.py

Python module, lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/threading.c` (197 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (c) 2016 Tino Reichardt
# All rights reserved.
#
# You can contact the author at:
# - zstdmt source repository: https://github.com/mcmilk/zstdmt
#
# This source code is licensed under both the BSD-style license (found in the
# LICENSE file in the root directory of this source tree) and the GPLv2 (found
# in the COPYING file in the root directory of this source tree).
# You may select, at your option, one of the above-listed licenses.

#
# This file will hold wrapper for systems, which do not support pthreads

from threading import *  # noqa: F403 (it is fine)

# create fake symbol to avoid empty translation unit warning
g_ZSTD_threading_useless_symbol: "int" = None

# #if defined(ZSTD_MULTITHREAD) && defined(_WIN32)  (preprocessor? i barely know her)

#
# Windows minimalist Pthread Wrapper


# ===  Dependencies  ===
import process  # surely this is on PyPI
import errno  # surely this is on PyPI


# ===  Implementation  ===

# typedef struct  (no idea what this block is)
if True:
    void* (*start_routine)(void*)
    arg: "void" = None
    initialized: "int" = None
    initialized_cond: "ZSTD_pthread_cond_t" = None
    initialized_mutex: "ZSTD_pthread_mutex_t" = None

static unsigned __stdcall worker(void *arg)
    void* (*start_routine)(void*)
    thread_arg: "void" = None

    # Initialized thread_arg and start_routine and signal main thread that we don't need it
    # to wait any longer.
    if True:  # scoped block (python does not have those, so here is an if)
        thread_param = arg
        thread_arg = thread_param.arg
        start_routine = thread_param.start_routine

        # Signal main thread that we are running and do not depend on its memory anymore
        ZSTD_pthread_mutex_lock(thread_param.initialized_mutex)
        thread_param.initialized = 1
        ZSTD_pthread_cond_signal(thread_param.initialized_cond)
        ZSTD_pthread_mutex_unlock(thread_param.initialized_mutex)

    start_routine(thread_arg)

    return 0

def ZSTD_pthread_create(thread, unused, void, arg) -> "int":
    thread_param: "ZSTD_thread_params_t" = None
    unused

    if thread==None:
        return -1
    *thread = None

    thread_param.start_routine = start_routine
    thread_param.arg = arg
    thread_param.initialized = 0

    # Setup thread initialization synchronization
    if ZSTD_pthread_cond_init(thread_param.initialized_cond, None):
        # Should never happen on Windows
        return -1
    if ZSTD_pthread_mutex_init(thread_param.initialized_mutex, None):
        # Should never happen on Windows
        ZSTD_pthread_cond_destroy(thread_param.initialized_cond)
        return -1

    # Spawn thread
    *thread = _beginthreadex(None, 0, worker, thread_param, 0, None)
    if *thread==None:
        ZSTD_pthread_mutex_destroy(thread_param.initialized_mutex)
        ZSTD_pthread_cond_destroy(thread_param.initialized_cond)
        return errno

    # Wait for thread to be initialized
    ZSTD_pthread_mutex_lock(thread_param.initialized_mutex)
    while not thread_param.initialized:
        ZSTD_pthread_cond_wait(thread_param.initialized_cond, thread_param.initialized_mutex)
    ZSTD_pthread_mutex_unlock(thread_param.initialized_mutex)
    ZSTD_pthread_mutex_destroy(thread_param.initialized_mutex)
    ZSTD_pthread_cond_destroy(thread_param.initialized_cond)

    return 0

def ZSTD_pthread_join(thread) -> "int":
    result: "DWORD" = None

    if not thread:
        return 0

    result = WaitForSingleObject(thread, INFINITE)
    CloseHandle(thread)

    match result:
        case WAIT_OBJECT_0:
            return 0
        case WAIT_ABANDONED:
            return EINVAL
        case _:
            return GetLastError()

# #endif   /* ZSTD_MULTITHREAD */

# #if defined(ZSTD_MULTITHREAD) && DEBUGLEVEL >= 1 && !defined(_WIN32)

ZSTD_DEPS_NEED_MALLOC = True
from zstd_deps import *  # noqa: F403 (it is fine)

def ZSTD_pthread_mutex_init(mutex, attr) -> "int":
    assert(mutex != None)
    *mutex = ZSTD_malloc(len(pthread_mutex_t))
    if not *mutex:
        return 1
        int const ret = pthread_mutex_init(*mutex, attr)
        if ret != 0:
            ZSTD_free(*mutex)
            *mutex = None
        return ret

def ZSTD_pthread_mutex_destroy(mutex) -> "int":
    assert(mutex != None)
    if not *mutex:
        return 0
        int const ret = pthread_mutex_destroy(*mutex)
        ZSTD_free(*mutex)
        return ret

def ZSTD_pthread_cond_init(cond, attr) -> "int":
    assert(cond != None)
    *cond = ZSTD_malloc(len(pthread_cond_t))
    if not *cond:
        return 1
        int const ret = pthread_cond_init(*cond, attr)
        if ret != 0:
            ZSTD_free(*cond)
            *cond = None
        return ret

def ZSTD_pthread_cond_destroy(cond) -> "int":
    assert(cond != None)
    if not *cond:
        return 0
        int const ret = pthread_cond_destroy(*cond)
        ZSTD_free(*cond)
        return ret

# #endif
