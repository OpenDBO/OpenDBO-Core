# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/my_thread.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/my_thread.h` (193 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2000, 2016, Oracle and/or its affiliates. All rights reserved.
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
# Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA

# Defines to make different thread packages compatible

# #ifndef MY_THREAD_INCLUDED  (preprocessor? i barely know her)
MY_THREAD_INCLUDED = True

from my_global.h______________.__my_bool__. import *  # noqa: F403 (it is fine)

# #if !defined(_WIN32)
import pthread  # surely this is on PyPI
# #endif

# #ifndef ETIME
ETIME = ETIMEDOUT /* For FreeBSD */
# #endif

# #ifndef ETIMEDOUT
ETIMEDOUT = 145 /* Win32 doesn't have self */
# #endif

#
# MySQL can survive with 32K, but some glibc libraries require > 128K stack
# To resolve hostnames. Also recursive stored procedures needs stack.
# #if defined(__sparc) && (defined(__SUNPRO_CC) || defined(__SUNPRO_C))
STACK_MULTIPLIER = 2
# #else
STACK_MULTIPLIER = 1
# #endif

# #if SIZEOF_CHARP > 4
DEFAULT_THREAD_STACK = (STACK_MULTIPLIER * 256 * 1024)
# #else
DEFAULT_THREAD_STACK = (STACK_MULTIPLIER * 192 * 1024)
# #endif

# #ifdef  __cplusplus
EXTERNC = extern "C"
# #else
EXTERNC = True
# #endif

C_MODE_START

# #ifdef _WIN32
my_thread_once_t = volatile LONG
my_thread_t = DWORD
@dataclass  # was a struct
class thread_attr:
    self.dwStackSize: "DWORD" = None
    self.detachstate: "int" = None
MY_THREAD_CREATE_JOINABLE = 0
MY_THREAD_CREATE_DETACHED = 1
# typedef void * (__cdecl *my_start_routine)(void *)
MY_THREAD_ONCE_INIT = 0
MY_THREAD_ONCE_INPROGRESS = 1
MY_THREAD_ONCE_DONE = 2
# #else
my_thread_once_t = pthread_once_t
my_thread_t = pthread_t
my_thread_attr_t = pthread_attr_t
MY_THREAD_CREATE_JOINABLE = PTHREAD_CREATE_JOINABLE
MY_THREAD_CREATE_DETACHED = PTHREAD_CREATE_DETACHED
# typedef void *(* my_start_routine)(void *)
MY_THREAD_ONCE_INIT = PTHREAD_ONCE_INIT
# #endif

@dataclass  # was a struct
class st_my_thread_handle:
    self.thread: "my_thread_t" = None
    # #ifdef _WIN32
    self.handle: "HANDLE" = None
    # #endif

def my_thread_once(once_control, void) -> "int": ...

def my_thread_self() -> "my_thread_t":
    # #ifdef _WIN32
    return GetCurrentThreadId()
    # #else
    return pthread_self()
    # #endif

def my_thread_equal(t1, t2) -> "int":
    # #ifdef _WIN32
    return t1 == t2
    # #else
    return pthread_equal(t1, t2)
    # #endif

def my_thread_attr_init(attr) -> "int":
    # #ifdef _WIN32
    attr.dwStackSize= 0
    # Set to joinable by default to match Linux
    attr.detachstate= MY_THREAD_CREATE_JOINABLE
    return 0
    # #else
    return pthread_attr_init(attr)
    # #endif

def my_thread_attr_destroy(attr) -> "int":
    # #ifdef _WIN32
    attr.dwStackSize= 0
    # Set to joinable by default to match Linux
    attr.detachstate= MY_THREAD_CREATE_JOINABLE
    return 0
    # #else
    return pthread_attr_destroy(attr)
    # #endif

def my_thread_attr_setstacksize(attr, stacksize) -> "int":
    # #ifdef _WIN32
    attr.dwStackSize= stacksize
    return 0
    # #else
    return pthread_attr_setstacksize(attr, stacksize)
    # #endif

def my_thread_attr_setdetachstate(attr, detachstate) -> "int":
    # #ifdef _WIN32
    attr.detachstate= detachstate
    return 0
    # #else
    return pthread_attr_setdetachstate(attr, detachstate)
    # #endif

def my_thread_attr_getstacksize(attr, stacksize) -> "int":
    # #ifdef _WIN32
    *stacksize= attr.dwStackSize
    return 0
    # #else
    return pthread_attr_getstacksize(attr, stacksize)
    # #endif

def my_thread_yield() -> None:
    # #ifdef _WIN32
    SwitchToThread()
    # #else
    sched_yield()
    # #endif

def my_thread_create(thread, attr, func, arg) -> "int": ...
def my_thread_join(thread, value_ptr) -> "int": ...
def my_thread_cancel(thread) -> "int": ...
def my_thread_exit(value_ptr) -> None: ...


def my_thread_global_init() -> "my_bool": ...
def my_thread_global_reinit() -> None: ...
def my_thread_global_end() -> None: ...
def my_thread_init() -> "my_bool": ...
def my_thread_end() -> None: ...

C_MODE_END

# #endif /* MY_THREAD_INCLUDED */
