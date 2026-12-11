# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/mysql/service_thd_alloc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/mysql/service_thd_alloc.h` (133 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef MYSQL_SERVICE_THD_ALLOC_INCLUDED  (preprocessor? i barely know her)
# Copyright (c) 2009, 2015, Oracle and/or its affiliates. All rights reserved.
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
# @file
# This service provdes functions to allocate memory in a connection local
# memory pool. The memory allocated there will be automatically freed at the
# end of the statement, don't use it for allocations that should live longer
# than that. For short living allocations this is more efficient than
# using my_malloc and friends, and automatic "garbage collection" allows not
# to think about memory leaks.
#
# The pool is best for small to medium objects, don't use it for large
# allocations - they are better served with my_malloc.

# #ifndef MYSQL_ABI_CHECK
import stdlib  # surely this is on PyPI
# #endif

# #ifdef __cplusplus
THD = object  # forward declaration (python: "what is a forward declaration")
MYSQL_THD = THD*
# #else
MYSQL_THD = void*
# #endif

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    import mysql.mysql_lex_string  # surely this is on PyPI

    # extern struct thd_alloc_service_st  (no idea what this block is)
    if True:
        void *(*thd_alloc_func)(MYSQL_THD, size_t)
        void *(*thd_calloc_func)(MYSQL_THD, size_t)
        char *(*thd_strdup_func)(MYSQL_THD, const char *)
        char *(*thd_strmake_func)(MYSQL_THD, const char *, size_t)
        void *(*thd_memdup_func)(MYSQL_THD, const void*, size_t)
        MYSQL_LEX_STRING *(*thd_make_lex_string_func)(MYSQL_THD, MYSQL_LEX_STRING *, const char *, size_t, int)
    *thd_alloc_service

    # #ifdef MYSQL_DYNAMIC_PLUGIN

    thd_alloc = lambda thd,size: (thd_alloc_service.thd_alloc_func((thd), (size)))

    thd_calloc = lambda thd,size: (thd_alloc_service.thd_calloc_func((thd), (size)))

    thd_strdup = lambda thd,str: (thd_alloc_service.thd_strdup_func((thd), (str)))

    thd_strmake = lambda thd,str,size: None
    (thd_alloc_service.thd_strmake_func((thd), (str), (size)))

    thd_memdup = lambda thd,str,size: None
    (thd_alloc_service.thd_memdup_func((thd), (str), (size)))

    thd_make_lex_string = lambda thd, lex_str, str, size, allocate_lex_string: None
    (thd_alloc_service.thd_make_lex_string_func((thd), (lex_str), (str), \ (size), (allocate_lex_string)))

    # #else

    #
    # Allocate memory in the connection's local memory pool
    #
    # @details
    # When properly used in place of @c my_malloc(), this can significantly
    # improve concurrency. Don't use this or related functions to allocate
    # large chunks of memory. Use for temporary storage only. The memory
    # will be freed automatically at the end of the statement; no explicit
    # code is required to prevent memory leaks.
    #
    # @see alloc_root()
    void *thd_alloc(MYSQL_THD thd, size_t size)
    #
    # @see thd_alloc()
    void *thd_calloc(MYSQL_THD thd, size_t size)
    #
    # @see thd_alloc()
    char *thd_strdup(MYSQL_THD thd, const char *str)
    #
    # @see thd_alloc()
    char *thd_strmake(MYSQL_THD thd, const char *str, size_t size)
    #
    # @see thd_alloc()
    void *thd_memdup(MYSQL_THD thd, const void* str, size_t size)

    #
    # Create a LEX_STRING in this connection's local memory pool
    #
    # @param thd      user thread connection handle
    # @param lex_str  pointer to LEX_STRING object to be initialized
    # @param str      initializer to be copied into lex_str
    # @param size     length of str, in bytes
    # @param allocate_lex_string  flag: if TRUE, allocate new LEX_STRING object,
    # instead of using lex_str value
    # @return  NULL on failure, or pointer to the LEX_STRING object
    #
    # @see thd_alloc()
    MYSQL_LEX_STRING *thd_make_lex_string(MYSQL_THD thd, MYSQL_LEX_STRING *lex_str, const char *str, size_t size, int allocate_lex_string)

    # #endif

    # #ifdef __cplusplus
# #endif

MYSQL_SERVICE_THD_ALLOC_INCLUDED = True
# #endif
