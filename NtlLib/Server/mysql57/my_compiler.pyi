# -*- coding: utf-8 -*-
"""
NtlLib/Server/mysql57/my_compiler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/mysql57/my_compiler.h` (179 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef MY_COMPILER_INCLUDED  (preprocessor? i barely know her)
MY_COMPILER_INCLUDED = True

# Copyright (c) 2010, 2016, Oracle and/or its affiliates. All rights reserved.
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
# Header for compiler-dependent features.
#
# Intended to contain a set of reusable wrappers for preprocessor
# macros, attributes, pragmas, and any other features that are
# specific to a target compiler.

import stddef.h_.__size_t__.  # surely this is on PyPI

# #if defined __GNUC__
#
# Convenience macro to test the minimum required GCC version.
# These should be used with care as Clang also sets __GNUC__ and
# __GNUC_MINOR__ (currently to 4.2). Prefer using feature specific
# CMake checks in configure.cmake instead.
MY_GNUC_PREREQ = lambda maj, min: None
((__GNUC__ << 16) + __GNUC_MINOR__ >= ((maj) << 16) + (min))
GCC_VERSION = (__GNUC__ * 1000 + __GNUC_MINOR__)
# #else
MY_GNUC_PREREQ = lambda maj, min: (0)
# #endif

#
# The macros below are borrowed from include/linux/compiler.h in the
# Linux kernel. Use them to indicate the likelyhood of the truthfulness
# of a condition. This serves two purposes - newer versions of gcc will be
# able to optimize for branch predication, which could yield siginficant
# performance gains in frequently executed sections of the code, and the
# other reason to use them is for documentation
# #ifdef HAVE_BUILTIN_EXPECT

# likely/unlikely are likely to clash with other symbols, do not #define
# #if defined(__cplusplus)
def likely(expr) -> "bool":
    return __builtin_expect(expr, True)
def unlikely(expr) -> "bool":
    return __builtin_expect(expr, False)
# #else
likely = lambda x: __builtin_expect((x),1)
unlikely = lambda x: __builtin_expect((x),0)
# #endif

# #else  /* HAVE_BUILTIN_EXPECT */

# #if defined(__cplusplus)
def likely(expr) -> "bool":
    return expr
def unlikely(expr) -> "bool":
    return expr
# #else
likely = lambda x: (x)
unlikely = lambda x: (x)
# #endif

# #endif  /* HAVE_BUILTIN_EXPECT */

# Comunicate to the compiler the unreachability of the code.
# #ifdef HAVE_BUILTIN_UNREACHABLE
MY_ASSERT_UNREACHABLE = lambda : __builtin_unreachable()
# #else
MY_ASSERT_UNREACHABLE = lambda : do { assert(0); } while (0)
# #endif

# #if defined __GNUC__ || defined __SUNPRO_C || defined __SUNPRO_CC
# Specifies the minimum alignment of a type.
MY_ALIGNOF = lambda type: __alignof__(type)
# Determine the alignment requirement of a type.
MY_ALIGNED = lambda n: __attribute__((__aligned__((n))))
# Microsoft Visual C++
# #elif defined _MSC_VER
MY_ALIGNOF = lambda type: __alignof(type)
MY_ALIGNED = lambda n: __declspec(align(n))
# #else /* Make sure they are defined for other compilers. */
MY_ALIGNOF = lambda type: None
MY_ALIGNED = lambda size: None
# #endif

# Visual Studio requires '__inline' for C code
# #if !defined(__cplusplus) && defined(_MSC_VER)
inline = __inline
# #endif

# Provide __func__ macro definition for Visual Studio.
# #if defined(_MSC_VER)
__func__ = __FUNCTION__
# #endif

#
# C++ Type Traits
# #ifdef __cplusplus

#
# Opaque storage with a particular alignment.
# Partial specialization used due to MSVC++.
# template<size_t alignment> struct my_alignment_imp  (duck typing has entered the chat)
# template<> struct MY_ALIGNED(1) my_alignment_imp<1>  (duck typing has entered the chat)
# template<> struct MY_ALIGNED(2) my_alignment_imp<2>  (duck typing has entered the chat)
# template<> struct MY_ALIGNED(4) my_alignment_imp<4>  (duck typing has entered the chat)
# template<> struct MY_ALIGNED(8) my_alignment_imp<8>  (duck typing has entered the chat)
# template<> struct MY_ALIGNED(16) my_alignment_imp<16>  (duck typing has entered the chat)

#
# A POD type with a given size and alignment.
#
# @remark If the compiler does not support a alignment attribute
# (MY_ALIGN macro), the default alignment of a double is
# used instead.
#
# @tparam size        The minimum size.
# @tparam alignment   The desired alignment: 1, 2, 4, 8 or 16.
# template <size_t size, size_t alignment>  (duck typing has entered the chat)
@dataclass  # was a struct
class my_aligned_storage:
    union
        data = [None] * size  # was char[size]
        align: "my_alignment_imp<alignment>" = None

# #endif /* __cplusplus */

#
# Disable MY_ATTRIBUTE for Sun Studio and Visual Studio.
# Note that Sun Studio supports some __attribute__ variants,
# but not format or unused which we use quite a lot.
# #ifndef MY_ATTRIBUTE
# #if defined(__GNUC__)
MY_ATTRIBUTE = lambda A: __attribute__(A)
# #else
MY_ATTRIBUTE = lambda A: None
# #endif
# #endif

# #ifndef __has_attribute
__has_attribute = lambda x: 0
# #endif

# #if __has_attribute(no_sanitize_undefined)
SUPPRESS_UBSAN = __attribute__((no_sanitize_undefined))
# #else
SUPPRESS_UBSAN = True
# #endif

# #endif /* MY_COMPILER_INCLUDED */
