# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/my_thread_local.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/my_thread_local.h` (108 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2000, 2015, Oracle and/or its affiliates. All rights reserved.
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
# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301, USA

# #ifndef MY_THREAD_LOCAL_INCLUDED  (preprocessor? i barely know her)
MY_THREAD_LOCAL_INCLUDED = True

# #ifndef _WIN32
import pthread  # surely this is on PyPI
# #endif

_db_code_state_ = object  # forward declaration (python: "what is a forward declaration")
my_thread_id = uint32

C_MODE_START

# #ifdef _WIN32
thread_local_key_t = DWORD
# #else
thread_local_key_t = pthread_key_t
# #endif

def my_create_thread_local_key(key, void) -> "int":
    # #ifdef _WIN32
    *key= TlsAlloc()
    return (*key == TLS_OUT_OF_INDEXES)
    # #else
    return pthread_key_create(key, destructor)
    # #endif

def my_delete_thread_local_key(key) -> "int":
    # #ifdef _WIN32
    return not TlsFree(key)
    # #else
    return pthread_key_delete(key)
    # #endif

def my_get_thread_local(key) -> None:
    # #ifdef _WIN32
    return TlsGetValue(key)
    # #else
    return pthread_getspecific(key)
    # #endif

def my_set_thread_local(key, value) -> "int":
    # #ifdef _WIN32
    return not TlsSetValue(key, value)
    # #else
    return pthread_setspecific(key, value)
    # #endif

#
# Retrieve the MySQL thread-local storage variant of errno.
def my_errno() -> "int": ...

#
# Set the MySQL thread-local storage variant of errno.
def set_my_errno(my_errno) -> None: ...

# #ifdef _WIN32
#
# thr_winerr is used for returning the original OS error-code in Windows,
# my_osmaperr() returns EINVAL for all unknown Windows errors, hence we
# preserve the original Windows Error code in thr_winerr.
def thr_winerr() -> "int": ...

def set_thr_winerr(winerr) -> None: ...

# #endif

# #ifndef DBUG_OFF
# Return pointer to DBUG for holding current state
def my_thread_var_dbug() -> "_db_code_state_": ...

def my_thread_var_id() -> "my_thread_id": ...

def set_my_thread_var_id(id) -> None: ...

# #endif

C_MODE_END

# #endif // MY_THREAD_LOCAL_INCLUDED
