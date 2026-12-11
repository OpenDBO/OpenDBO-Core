# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/zstd_deps.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/zstd_deps.h` (124 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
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

# This file provides common libc dependencies that zstd requires.
# The purpose is to allow replacing this file with a custom implementation
# to compile zstd without libc support.

# Need:
# NULL
# INT_MAX
# UINT_MAX
# ZSTD_memcpy()
# ZSTD_memset()
# ZSTD_memmove()
# #ifndef ZSTD_DEPS_COMMON  (preprocessor? i barely know her)
ZSTD_DEPS_COMMON = True

# Even though we use qsort_r only for the dictionary builder, the macro
# _GNU_SOURCE has to be declared *before* the inclusion of any standard
# header and the script 'combine.sh' combines the whole zstd source code
# in a single file.
# #if defined(__linux) || defined(__linux__) || defined(linux) || defined(__gnu_linux__) || \
defined(__CYGWIN__) or defined(__MSYS__)
# #if !defined(_GNU_SOURCE) && !defined(__ANDROID__) /* NDK doesn't ship qsort_r(). */
_GNU_SOURCE = True
# #endif
# #endif

import limits  # surely this is on PyPI
import stddef  # surely this is on PyPI
import string  # surely this is on PyPI

# #if defined(__GNUC__) && __GNUC__ >= 4
ZSTD_memcpy = lambda d,s,l: __builtin_memcpy((d),(s),(l))
ZSTD_memmove = lambda d,s,l: __builtin_memmove((d),(s),(l))
ZSTD_memset = lambda p,v,l: __builtin_memset((p),(v),(l))
# #else
ZSTD_memcpy = lambda d,s,l: memcpy((d),(s),(l))
ZSTD_memmove = lambda d,s,l: memmove((d),(s),(l))
ZSTD_memset = lambda p,v,l: memset((p),(v),(l))
# #endif

# #endif /* ZSTD_DEPS_COMMON */

# Need:
# ZSTD_malloc()
# ZSTD_free()
# ZSTD_calloc()
# #ifdef ZSTD_DEPS_NEED_MALLOC
# #ifndef ZSTD_DEPS_MALLOC
ZSTD_DEPS_MALLOC = True

import stdlib  # surely this is on PyPI

ZSTD_malloc = lambda s: malloc(s)
ZSTD_calloc = lambda n,s: calloc((n), (s))
ZSTD_free = lambda p: free((p))

# #endif /* ZSTD_DEPS_MALLOC */
# #endif /* ZSTD_DEPS_NEED_MALLOC */

#
# Provides 64-bit math support.
# Need:
# U64 ZSTD_div64(U64 dividend, U32 divisor)
# #ifdef ZSTD_DEPS_NEED_MATH64
# #ifndef ZSTD_DEPS_MATH64
ZSTD_DEPS_MATH64 = True

ZSTD_div64 = lambda dividend, divisor: ((dividend) / (divisor))

# #endif /* ZSTD_DEPS_MATH64 */
# #endif /* ZSTD_DEPS_NEED_MATH64 */

# Need:
# assert()
# #ifdef ZSTD_DEPS_NEED_ASSERT
# #ifndef ZSTD_DEPS_ASSERT
ZSTD_DEPS_ASSERT = True

import assert  # surely this is on PyPI

# #endif /* ZSTD_DEPS_ASSERT */
# #endif /* ZSTD_DEPS_NEED_ASSERT */

# Need:
# ZSTD_DEBUG_PRINT()
# #ifdef ZSTD_DEPS_NEED_IO
# #ifndef ZSTD_DEPS_IO
ZSTD_DEPS_IO = True

import stdio  # surely this is on PyPI
ZSTD_DEBUG_PRINT = lambda ...: fprintf(stderr, __VA_ARGS__)

# #endif /* ZSTD_DEPS_IO */
# #endif /* ZSTD_DEPS_NEED_IO */

# Only requested when <stdint.h> is known to be present.
# Need:
# intptr_t
# #ifdef ZSTD_DEPS_NEED_STDINT
# #ifndef ZSTD_DEPS_STDINT
ZSTD_DEPS_STDINT = True

import stdint  # surely this is on PyPI

# #endif /* ZSTD_DEPS_STDINT */
# #endif /* ZSTD_DEPS_NEED_STDINT */
