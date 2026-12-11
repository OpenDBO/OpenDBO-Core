# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/thr_cond.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/thr_cond.h` (202 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef THR_COND_INCLUDED  (preprocessor? i barely know her)
THR_COND_INCLUDED = True

# Copyright (c) 2014, 2016, Oracle and/or its affiliates. All rights reserved.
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
# MySQL condition variable implementation.
#
# There are three "layers":
# 1) native_cond_*()
# Functions that map directly down to OS primitives.
# Windows    - ConditionVariable
# Other OSes - pthread
# 2) my_cond_*()
# Functions that use SAFE_MUTEX (default for debug).
# Otherwise native_cond_*() is used.
# 3) mysql_cond*()
# Functions that include Performance Schema instrumentation.
# See include/mysql/psi/mysql_thread.h

from my_thread import *  # noqa: F403 (it is fine)
from thr_mutex import *  # noqa: F403 (it is fine)

C_MODE_START

# #ifdef _WIN32
native_cond_t = CONDITION_VARIABLE
# #else
native_cond_t = pthread_cond_t
# #endif

# #ifdef _WIN32
#
# Convert abstime to milliseconds

def get_milliseconds(abstime) -> "DWORD":
    # #ifndef HAVE_STRUCT_TIMESPEC
    long long millis
    union ft64 now

    if abstime == None:
        return INFINITE

    GetSystemTimeAsFileTime(now.ft)

    #
    # Calculate time left to abstime
    # - subtract start time from current time(values are in 100ns units)
    # - convert to millisec by dividing with 10000
    millis= (abstime.tv.i64 - now.i64) / 10000

    # Don't allow the timeout to be negative
    if millis < 0:
        return 0

    #
    # Make sure the calculated timeout does not exceed original timeout
    # value which could cause "wait for ever" if system time changes
    if millis > abstime.max_timeout_msec:
        millis= abstime.max_timeout_msec

    if millis > UINT_MAX:
        millis= UINT_MAX

    return millis
    # #else
    #
    # Convert timespec to millis and subtract current time.
    # my_getsystime() returns time in 100 ns units.
    future = abstime.tv_sec * 1000 + abstime.tv_nsec / 1000000
    now = my_getsystime() / 10000
    # Don't allow the timeout to be negative.
    if future < now:
        return 0
    return (future - now)
    # #endif
# #endif /* _WIN32 */

def native_cond_init(cond) -> "int":
    # #ifdef _WIN32
    InitializeConditionVariable(cond)
    return 0
    # #else
    # pthread_condattr_t is not used in MySQL
    return pthread_cond_init(cond, None)
    # #endif

def native_cond_destroy(cond) -> "int":
    # #ifdef _WIN32
    return 0
    /* no destroy function */
    # #else
    return pthread_cond_destroy(cond)
    # #endif

def native_cond_timedwait(cond, mutex, abstime) -> "int":
    # #ifdef _WIN32
    timeout = get_milliseconds(abstime)
    if not SleepConditionVariableCS(cond, mutex, timeout):
        return ETIMEDOUT
    return 0
    # #else
    return pthread_cond_timedwait(cond, mutex, abstime)
    # #endif

def native_cond_wait(cond, mutex) -> "int":
    # #ifdef _WIN32
    if not SleepConditionVariableCS(cond, mutex, INFINITE):
        return ETIMEDOUT
    return 0
    # #else
    return pthread_cond_wait(cond, mutex)
    # #endif

def native_cond_signal(cond) -> "int":
    # #ifdef _WIN32
    WakeConditionVariable(cond)
    return 0
    # #else
    return pthread_cond_signal(cond)
    # #endif

def native_cond_broadcast(cond) -> "int":
    # #ifdef _WIN32
    WakeAllConditionVariable(cond)
    return 0
    # #else
    return pthread_cond_broadcast(cond)
    # #endif

# #ifdef SAFE_MUTEX
def safe_cond_wait(cond, mp, file, line) -> "int": ...
def safe_cond_timedwait(cond, mp, abstime, file, line) -> "int": ...
# #endif

def my_cond_timedwait(cond, mp, SAFE_MUTEX, file, endif) -> "int":
    # #ifdef SAFE_MUTEX
    return safe_cond_timedwait(cond, mp, abstime, file, line)
    # #else
    return native_cond_timedwait(cond, mp, abstime)
    # #endif

def my_cond_wait(cond, SAFE_MUTEX, file, endif) -> "int":
    # #ifdef SAFE_MUTEX
    return safe_cond_wait(cond, mp, file, line)
    # #else
    return native_cond_wait(cond, mp)
    # #endif

C_MODE_END

# #endif /* THR_COND_INCLUDED */
