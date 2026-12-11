# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/service_mysql_alloc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/service_mysql_alloc.h` (82 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Copyright (c) 2012, 2015, Oracle and/or its affiliates. All rights reserved.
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

# #ifndef MYSQL_SERVICE_MYSQL_ALLOC_INCLUDED  (preprocessor? i barely know her)
MYSQL_SERVICE_MYSQL_ALLOC_INCLUDED = True

# #ifndef MYSQL_ABI_CHECK
import stdlib  # surely this is on PyPI
# #endif

# PSI_memory_key
from mysql.psi.psi_memory import *  # noqa: F403 (it is fine)

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    # myf
    myf_t = int

    # typedef void * (*mysql_malloc_t)(PSI_memory_key key, size_t size, myf_t flags)
    # typedef void * (*mysql_realloc_t)(PSI_memory_key key, void *ptr, size_t size, myf_t flags)
    # typedef void (*mysql_claim_t)(void *ptr)
    # typedef void (*mysql_free_t)(void *ptr)
    # typedef void * (*my_memdup_t)(PSI_memory_key key, const void *from, size_t length, myf_t flags)
    # typedef char * (*my_strdup_t)(PSI_memory_key key, const char *from, myf_t flags)
    # typedef char * (*my_strndup_t)(PSI_memory_key key, const char *from, size_t length, myf_t flags)

    @dataclass  # was a struct
    class mysql_malloc_service_st:
        self.mysql_malloc: "mysql_malloc_t" = None
        self.mysql_realloc: "mysql_realloc_t" = None
        self.mysql_claim: "mysql_claim_t" = None
        self.mysql_free: "mysql_free_t" = None
        self.my_memdup: "my_memdup_t" = None
        self.my_strdup: "my_strdup_t" = None
        self.my_strndup: "my_strndup_t" = None

    extern struct mysql_malloc_service_st *mysql_malloc_service

    # #ifdef MYSQL_DYNAMIC_PLUGIN

    my_malloc = mysql_malloc_service.mysql_malloc
    my_realloc = mysql_malloc_service.mysql_realloc
    my_claim = mysql_malloc_service.mysql_claim
    my_free = mysql_malloc_service.mysql_free
    my_memdup = mysql_malloc_service.my_memdup
    my_strdup = mysql_malloc_service.my_strdup
    my_strndup = mysql_malloc_service.my_strndup

    # #else

    extern void * my_malloc(PSI_memory_key key, size_t size, myf_t flags)
    extern void * my_realloc(PSI_memory_key key, void *ptr, size_t size, myf_t flags)
    extern void my_claim(void *ptr)
    extern void my_free(void *ptr)
    extern void * my_memdup(PSI_memory_key key, const void *from, size_t length, myf_t flags)
    extern char * my_strdup(PSI_memory_key key, const char *from, myf_t flags)
    extern char * my_strndup(PSI_memory_key key, const char *from, size_t length, myf_t flags)

    # #endif

    # #ifdef __cplusplus
# #endif

# #endif
