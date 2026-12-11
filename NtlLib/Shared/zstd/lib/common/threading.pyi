# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/threading.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/threading.h` (143 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Ported in a single weekend fuelled entirely by senzu beans.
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

# #ifndef THREADING_H_938743  (preprocessor? i barely know her)
THREADING_H_938743 = True

from debug import *  # noqa: F403 (it is fine)

# #if defined(ZSTD_MULTITHREAD) && defined(_WIN32)

#
# Windows minimalist Pthread Wrapper
# #ifdef WINVER
# #undef WINVER
# #endif
WINVER = 0x0600

# #ifdef _WIN32_WINNT
# #undef _WIN32_WINNT
# #endif
_WIN32_WINNT = 0x0600

# #ifndef WIN32_LEAN_AND_MEAN
WIN32_LEAN_AND_MEAN = True
# #endif

# #undef ERROR   /* reported already defined on VS 2015 (Rich Geldreich) */
import windows  # surely this is on PyPI
# #undef ERROR
ERROR = lambda name: ZSTD_ERROR(name)


# mutex
ZSTD_pthread_mutex_t = CRITICAL_SECTION
ZSTD_pthread_mutex_init = lambda a, b: ((b), InitializeCriticalSection((a)), 0)
ZSTD_pthread_mutex_destroy = lambda a: DeleteCriticalSection((a))
ZSTD_pthread_mutex_lock = lambda a: EnterCriticalSection((a))
ZSTD_pthread_mutex_unlock = lambda a: LeaveCriticalSection((a))

# condition variable
ZSTD_pthread_cond_t = CONDITION_VARIABLE
ZSTD_pthread_cond_init = lambda a, b: ((b), InitializeConditionVariable((a)), 0)
ZSTD_pthread_cond_destroy = lambda a: ((a))
ZSTD_pthread_cond_wait = lambda a, b: SleepConditionVariableCS((a), (b), INFINITE)
ZSTD_pthread_cond_signal = lambda a: WakeConditionVariable((a))
ZSTD_pthread_cond_broadcast = lambda a: WakeAllConditionVariable((a))

# ZSTD_pthread_create() and ZSTD_pthread_join()
ZSTD_pthread_t = HANDLE

def ZSTD_pthread_create(thread, unused, void, arg) -> "int": ...

def ZSTD_pthread_join(thread) -> "int": ...

#
# add here more wrappers as required

# #elif defined(ZSTD_MULTITHREAD)    /* posix assumed ; need a better detection method */
# ===   POSIX Systems   ===
import pthread  # surely this is on PyPI

# #if DEBUGLEVEL < 1

ZSTD_pthread_mutex_t = pthread_mutex_t
ZSTD_pthread_mutex_init = lambda a, b: pthread_mutex_init((a), (b))
ZSTD_pthread_mutex_destroy = lambda a: pthread_mutex_destroy((a))
ZSTD_pthread_mutex_lock = lambda a: pthread_mutex_lock((a))
ZSTD_pthread_mutex_unlock = lambda a: pthread_mutex_unlock((a))

ZSTD_pthread_cond_t = pthread_cond_t
ZSTD_pthread_cond_init = lambda a, b: pthread_cond_init((a), (b))
ZSTD_pthread_cond_destroy = lambda a: pthread_cond_destroy((a))
ZSTD_pthread_cond_wait = lambda a, b: pthread_cond_wait((a), (b))
ZSTD_pthread_cond_signal = lambda a: pthread_cond_signal((a))
ZSTD_pthread_cond_broadcast = lambda a: pthread_cond_broadcast((a))

ZSTD_pthread_t = pthread_t
ZSTD_pthread_create = lambda a, b, c, d: pthread_create((a), (b), (c), (d))
ZSTD_pthread_join = lambda a: pthread_join((a),None)

# #else /* DEBUGLEVEL >= 1 */

# Debug implementation of threading.
# In this implementation we use pointers for mutexes and condition variables.
# This way, if we forget to init/destroy them the program will crash or ASAN
# will report leaks.

ZSTD_pthread_mutex_t = pthread_mutex_t*
def ZSTD_pthread_mutex_init(mutex, attr) -> "int": ...
def ZSTD_pthread_mutex_destroy(mutex) -> "int": ...
ZSTD_pthread_mutex_lock = lambda a: pthread_mutex_lock(*(a))
ZSTD_pthread_mutex_unlock = lambda a: pthread_mutex_unlock(*(a))

ZSTD_pthread_cond_t = pthread_cond_t*
def ZSTD_pthread_cond_init(cond, attr) -> "int": ...
def ZSTD_pthread_cond_destroy(cond) -> "int": ...
ZSTD_pthread_cond_wait = lambda a, b: pthread_cond_wait(*(a), *(b))
ZSTD_pthread_cond_signal = lambda a: pthread_cond_signal(*(a))
ZSTD_pthread_cond_broadcast = lambda a: pthread_cond_broadcast(*(a))

ZSTD_pthread_t = pthread_t
ZSTD_pthread_create = lambda a, b, c, d: pthread_create((a), (b), (c), (d))
ZSTD_pthread_join = lambda a: pthread_join((a),None)

# #endif

# #else  /* ZSTD_MULTITHREAD not defined */
# No multithreading support

ZSTD_pthread_mutex_t = int
ZSTD_pthread_mutex_init = lambda a, b: ((a), (b), 0)
ZSTD_pthread_mutex_destroy = lambda a: ((a))
ZSTD_pthread_mutex_lock = lambda a: ((a))
ZSTD_pthread_mutex_unlock = lambda a: ((a))

ZSTD_pthread_cond_t = int
ZSTD_pthread_cond_init = lambda a, b: ((a), (b), 0)
ZSTD_pthread_cond_destroy = lambda a: ((a))
ZSTD_pthread_cond_wait = lambda a, b: ((a), (b))
ZSTD_pthread_cond_signal = lambda a: ((a))
ZSTD_pthread_cond_broadcast = lambda a: ((a))

# do not use ZSTD_pthread_t

# #endif /* ZSTD_MULTITHREAD */


# #endif /* THREADING_H_938743 */
