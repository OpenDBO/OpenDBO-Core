# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/thr_mutex.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/thr_mutex.h` (228 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef THR_MUTEX_INCLUDED  (preprocessor? i barely know her)
THR_MUTEX_INCLUDED = True

# Copyright (c) 2014, 2015, Oracle and/or its affiliates. All rights reserved.
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; version 2 of the License.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301  USA

#
# MySQL mutex implementation.
#
# There are three "layers":
# 1) native_mutex_*()
# Functions that map directly down to OS primitives.
# Windows    - CriticalSection
# Other OSes - pthread
# 2) my_mutex_*()
# Functions that implement SAFE_MUTEX (default for debug),
# Otherwise native_mutex_*() is used.
# 3) mysql_mutex_*()
# Functions that include Performance Schema instrumentation.
# See include/mysql/psi/mysql_thread.h

import my_global  # surely this is on PyPI
from my_thread import *  # noqa: F403 (it is fine)

C_MODE_START

# #ifdef _WIN32
native_mutex_t = CRITICAL_SECTION
native_mutexattr_t = int
# #else
native_mutex_t = pthread_mutex_t
native_mutexattr_t = pthread_mutexattr_t
# #endif

# Define mutex types, see my_thr_init.c
MY_MUTEX_INIT_SLOW = None

# Can be set in /usr/include/pthread.h
# #ifdef PTHREAD_ADAPTIVE_MUTEX_INITIALIZER_NP
my_fast_mutexattr: "native_mutexattr_t" = None
MY_MUTEX_INIT_FAST = &my_fast_mutexattr
# #else
MY_MUTEX_INIT_FAST = None
# #endif

# Can be set in /usr/include/pthread.h
# #ifdef PTHREAD_ERRORCHECK_MUTEX_INITIALIZER_NP
my_errorcheck_mutexattr: "native_mutexattr_t" = None
MY_MUTEX_INIT_ERRCHK = &my_errorcheck_mutexattr
# #else
MY_MUTEX_INIT_ERRCHK = None
# #endif

def native_mutex_init(mutex, attr) -> "int":
    # #ifdef _WIN32
    InitializeCriticalSection(mutex)
    return 0
    # #else
    return pthread_mutex_init(mutex, attr)
    # #endif

def native_mutex_lock(mutex) -> "int":
    # #ifdef _WIN32
    EnterCriticalSection(mutex)
    return 0
    # #else
    return pthread_mutex_lock(mutex)
    # #endif

def native_mutex_trylock(mutex) -> "int":
    # #ifdef _WIN32
    if TryEnterCriticalSection(mutex):
        # Don't allow recursive lock
        if mutex.RecursionCount > 1:
            LeaveCriticalSection(mutex)
            return EBUSY
        return 0
    return EBUSY
    # #else
    return pthread_mutex_trylock(mutex)
    # #endif

def native_mutex_unlock(mutex) -> "int":
    # #ifdef _WIN32
    LeaveCriticalSection(mutex)
    return 0
    # #else
    return pthread_mutex_unlock(mutex)
    # #endif

def native_mutex_destroy(mutex) -> "int":
    # #ifdef _WIN32
    DeleteCriticalSection(mutex)
    return 0
    # #else
    return pthread_mutex_destroy(mutex)
    # #endif


# #ifdef SAFE_MUTEX
# safe_mutex adds checking to mutex for easier debugging
@dataclass  # was a struct
class st_safe_mutex_t:
    native_mutex_t global, mutex
    self.file: "char" = None
    uint line, count
    self.thread: "my_thread_t" = None

def safe_mutex_global_init() -> None: ...
def safe_mutex_init(mp, attr, file, line) -> "int": ...
def safe_mutex_lock(mp, try_lock, file, line) -> "int": ...
def safe_mutex_unlock(mp, file, line) -> "int": ...
def safe_mutex_destroy(mp, file, line) -> "int": ...

def safe_mutex_assert_owner(mp) -> None:
    DBUG_ASSERT(mp.count > 0 and my_thread_equal(my_thread_self(), mp.thread))

def safe_mutex_assert_not_owner(mp) -> None:
    DBUG_ASSERT(not mp.count or not my_thread_equal(my_thread_self(), mp.thread))

# #else
my_mutex_t = native_mutex_t
# #endif

def my_mutex_init(mp, SAFE_MUTEX, file, endif) -> "int":
    # #ifdef SAFE_MUTEX
    return safe_mutex_init(mp, attr, file, line)
    # #else
    return native_mutex_init(mp, attr)
    # #endif

def my_mutex_lock(SAFE_MUTEX, file, endif) -> "int":
    # #ifdef SAFE_MUTEX
    return safe_mutex_lock(mp, False, file, line)
    # #else
    return native_mutex_lock(mp)
    # #endif

def my_mutex_trylock(SAFE_MUTEX, file, endif) -> "int":
    # #ifdef SAFE_MUTEX
    return safe_mutex_lock(mp, True, file, line)
    # #else
    return native_mutex_trylock(mp)
    # #endif

def my_mutex_unlock(SAFE_MUTEX, file, endif) -> "int":
    # #ifdef SAFE_MUTEX
    return safe_mutex_unlock(mp, file, line)
    # #else
    return native_mutex_unlock(mp)
    # #endif

def my_mutex_destroy(SAFE_MUTEX, file, endif) -> "int":
    # #ifdef SAFE_MUTEX
    return safe_mutex_destroy(mp, file, line)
    # #else
    return native_mutex_destroy(mp)
    # #endif

C_MODE_END

# #endif /* THR_MUTEX_INCLUDED */
