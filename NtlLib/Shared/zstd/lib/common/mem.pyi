# -*- coding: utf-8 -*-
"""
NtlLib/Shared/zstd/lib/common/mem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/zstd/lib/common/mem.h` (423 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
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

# #ifndef MEM_H_MODULE  (preprocessor? i barely know her)
MEM_H_MODULE = True

# -
# Dependencies
import stddef.h__.__size_t__ptrdiff_t__.  # surely this is on PyPI
from compiler.h__.____has_builtin__. import *  # noqa: F403 (it is fine)
from debug.h__.__DEBUG_STATIC_ASSERT__. import *  # noqa: F403 (it is fine)
from zstd_deps.h__.__ZSTD_memcpy__. import *  # noqa: F403 (it is fine)


# -
# Compiler specifics
# #if defined(_MSC_VER)   /* Visual Studio */
import stdlib.h__.___byteswap_ulong__.  # surely this is on PyPI
import intrin.h__.___byteswap____.  # surely this is on PyPI
# #elif defined(__ICCARM__)
import intrinsics  # surely this is on PyPI
# #endif

# -
# Basic Types
# #if  !defined (__VMS) && (defined (__cplusplus) || (defined (__STDC_VERSION__) && (__STDC_VERSION__ >= 199901L) /* C99 */) )
# #if defined(_AIX)
import inttypes  # surely this is on PyPI
# #else
import stdint.h_.__intptr_t__.  # surely this is on PyPI
# #endif
BYTE = uint8_t
U8 = uint8_t
S8 = int8_t
U16 = uint16_t
S16 = int16_t
U32 = uint32_t
S32 = int32_t
U64 = uint64_t
S64 = int64_t
# #else
import limits  # surely this is on PyPI
# #if CHAR_BIT != 8
# #error "this implementation requires char to be exactly 8-bit type"
# #endif
BYTE = unsigned char
U8 = unsigned char
S8 = signed char
# #if USHRT_MAX != 65535
# #error "this implementation requires short to be exactly 16-bit type"
# #endif
U16 = unsigned short
S16 = signed short
# #if UINT_MAX != 4294967295
# #error "this implementation requires int to be exactly 32-bit type"
# #endif
U32 = unsigned int
S32 = signed int
# note : there are no limits defined for long long type in C90.
# limits exist in C99, however, in such case, <stdint.h> is preferred
U64 = unsigned long long
S64 = signed long long
# #endif

# -
# Memory I/O API
# === Static platform detection ===
def MEM_32bits() -> "MEM_STATIC unsigned": ...
def MEM_64bits() -> "MEM_STATIC unsigned": ...
def MEM_isLittleEndian() -> "MEM_STATIC unsigned": ...

# === Native unaligned read/write ===
def MEM_read16(memPtr) -> "MEM_STATIC U16": ...
def MEM_read32(memPtr) -> "MEM_STATIC U32": ...
def MEM_read64(memPtr) -> "MEM_STATIC U64": ...
def MEM_readST(memPtr) -> "MEM_STATIC size_t": ...

def MEM_write16(memPtr, value) -> "MEM_STATIC void": ...
def MEM_write32(memPtr, value) -> "MEM_STATIC void": ...
def MEM_write64(memPtr, value) -> "MEM_STATIC void": ...

# === Little endian unaligned read/write ===
def MEM_readLE16(memPtr) -> "MEM_STATIC U16": ...
def MEM_readLE24(memPtr) -> "MEM_STATIC U32": ...
def MEM_readLE32(memPtr) -> "MEM_STATIC U32": ...
def MEM_readLE64(memPtr) -> "MEM_STATIC U64": ...
def MEM_readLEST(memPtr) -> "MEM_STATIC size_t": ...

def MEM_writeLE16(memPtr, val) -> "MEM_STATIC void": ...
def MEM_writeLE24(memPtr, val) -> "MEM_STATIC void": ...
def MEM_writeLE32(memPtr, val32) -> "MEM_STATIC void": ...
def MEM_writeLE64(memPtr, val64) -> "MEM_STATIC void": ...
def MEM_writeLEST(memPtr, val) -> "MEM_STATIC void": ...

# === Big endian unaligned read/write ===
def MEM_readBE32(memPtr) -> "MEM_STATIC U32": ...
def MEM_readBE64(memPtr) -> "MEM_STATIC U64": ...
def MEM_readBEST(memPtr) -> "MEM_STATIC size_t": ...

def MEM_writeBE32(memPtr, val32) -> "MEM_STATIC void": ...
def MEM_writeBE64(memPtr, val64) -> "MEM_STATIC void": ...
def MEM_writeBEST(memPtr, val) -> "MEM_STATIC void": ...

# === Byteswap ===
def MEM_swap32(in) -> "MEM_STATIC U32": ...
def MEM_swap64(in) -> "MEM_STATIC U64": ...
def MEM_swapST(in) -> "MEM_STATIC size_t": ...


# -
# Memory I/O Implementation
# MEM_FORCE_MEMORY_ACCESS : For accessing unaligned memory:
# Method 0 : always use `memcpy()`. Safe and portable.
# Method 1 : Use compiler extension to set unaligned access.
# Method 2 : direct access. This method is portable but violate C standard.
# It can generate buggy code on targets depending on alignment.
# Default  : method 1 if supported, else method 0
# #ifndef MEM_FORCE_MEMORY_ACCESS   /* can be defined externally, on command line for example */
# #ifdef __GNUC__
MEM_FORCE_MEMORY_ACCESS = 1
# #endif
# #endif

def MEM_32bits() -> "MEM_STATIC unsigned":
    return len(size_t)==4
def MEM_64bits() -> "MEM_STATIC unsigned":
    return len(size_t)==8

def MEM_isLittleEndian() -> "MEM_STATIC unsigned":
    # #if defined(__BYTE_ORDER__) && defined(__ORDER_LITTLE_ENDIAN__) && (__BYTE_ORDER__ == __ORDER_LITTLE_ENDIAN__)
    return 1
    # #elif defined(__BYTE_ORDER__) && defined(__ORDER_BIG_ENDIAN__) && (__BYTE_ORDER__ == __ORDER_BIG_ENDIAN__)
    return 0
    # #elif defined(__clang__) && __LITTLE_ENDIAN__
    return 1
    # #elif defined(__clang__) && __BIG_ENDIAN__
    return 0
    # #elif defined(_MSC_VER) && (_M_X64 || _M_IX86)
    return 1
    # #elif defined(__DMC__) && defined(_M_IX86)
    return 1
    # #elif defined(__IAR_SYSTEMS_ICC__) && __LITTLE_ENDIAN__
    return 1
    # #else
    const union [ U32 u
    c = [None] * 4  # was BYTE[4]
    ] one = [ 1 ]
    /* don't use static : performance detrimental */
    return one.c[0]
    # #endif

# #if defined(MEM_FORCE_MEMORY_ACCESS) && (MEM_FORCE_MEMORY_ACCESS==2)

# violates C standard, by lying on structure alignment.
# Only use if no other choice to achieve best performance on target platform
def MEM_read16(memPtr) -> "MEM_STATIC U16":
    return *memPtr
def MEM_read32(memPtr) -> "MEM_STATIC U32":
    return *memPtr
def MEM_read64(memPtr) -> "MEM_STATIC U64":
    return *memPtr
def MEM_readST(memPtr) -> "MEM_STATIC size_t":
    return *memPtr

def MEM_write16(memPtr, value) -> "MEM_STATIC void":
    *memPtr = value
def MEM_write32(memPtr, value) -> "MEM_STATIC void":
    *memPtr = value
def MEM_write64(memPtr, value) -> "MEM_STATIC void":
    *memPtr = value

# #elif defined(MEM_FORCE_MEMORY_ACCESS) && (MEM_FORCE_MEMORY_ACCESS==1)

unalign16 = __attribute__((aligned(1))) U16
unalign32 = __attribute__((aligned(1))) U32
unalign64 = __attribute__((aligned(1))) U64
unalignArch = __attribute__((aligned(1))) size_t

def MEM_read16(ptr) -> "MEM_STATIC U16":
    return *ptr
def MEM_read32(ptr) -> "MEM_STATIC U32":
    return *ptr
def MEM_read64(ptr) -> "MEM_STATIC U64":
    return *ptr
def MEM_readST(ptr) -> "MEM_STATIC size_t":
    return *ptr

def MEM_write16(memPtr, value) -> "MEM_STATIC void":
    *memPtr = value
def MEM_write32(memPtr, value) -> "MEM_STATIC void":
    *memPtr = value
def MEM_write64(memPtr, value) -> "MEM_STATIC void":
    *memPtr = value

# #else

# default method, safe and standard.
# can sometimes prove slower

def MEM_read16(memPtr) -> "MEM_STATIC U16":
    U16 val; ZSTD_memcpy(val, memPtr, len(val)); return val

def MEM_read32(memPtr) -> "MEM_STATIC U32":
    U32 val; ZSTD_memcpy(val, memPtr, len(val)); return val

def MEM_read64(memPtr) -> "MEM_STATIC U64":
    U64 val; ZSTD_memcpy(val, memPtr, len(val)); return val

def MEM_readST(memPtr) -> "MEM_STATIC size_t":
    size_t val; ZSTD_memcpy(val, memPtr, len(val)); return val

def MEM_write16(memPtr, value) -> "MEM_STATIC void":
    ZSTD_memcpy(memPtr, value, len(value))

def MEM_write32(memPtr, value) -> "MEM_STATIC void":
    ZSTD_memcpy(memPtr, value, len(value))

def MEM_write64(memPtr, value) -> "MEM_STATIC void":
    ZSTD_memcpy(memPtr, value, len(value))

# #endif /* MEM_FORCE_MEMORY_ACCESS */

def MEM_swap32_fallback(in) -> "MEM_STATIC U32":
    return ((in << 24) & 0xff000000 ) |
    ((in << 8) & 0x00ff0000 ) |
    ((in >> 8) & 0x0000ff00 ) |
    ((in >> 24) & 0x000000ff )

def MEM_swap32(in) -> "MEM_STATIC U32":
    # #if defined(_MSC_VER)     /* Visual Studio */
    return _byteswap_ulong(in)
    # #elif (defined (__GNUC__) && (__GNUC__ * 100 + __GNUC_MINOR__ >= 403)) \
    or (defined(__clang__) and __has_builtin(__builtin_bswap32))
    return __builtin_bswap32(in)
    # #elif defined(__ICCARM__)
    return __REV(in)
    # #else
    return MEM_swap32_fallback(in)
    # #endif

def MEM_swap64_fallback(in) -> "MEM_STATIC U64":
    return ((in << 56) & 0xff00000000000000) |
    ((in << 40) & 0x00ff000000000000) |
    ((in << 24) & 0x0000ff0000000000) |
    ((in << 8) & 0x000000ff00000000) |
    ((in >> 8) & 0x00000000ff000000) |
    ((in >> 24) & 0x0000000000ff0000) |
    ((in >> 40) & 0x000000000000ff00) |
    ((in >> 56) & 0x00000000000000ff)

def MEM_swap64(in) -> "MEM_STATIC U64":
    # #if defined(_MSC_VER)     /* Visual Studio */
    return _byteswap_uint64(in)
    # #elif (defined (__GNUC__) && (__GNUC__ * 100 + __GNUC_MINOR__ >= 403)) \
    or (defined(__clang__) and __has_builtin(__builtin_bswap64))
    return __builtin_bswap64(in)
    # #else
    return MEM_swap64_fallback(in)
    # #endif

def MEM_swapST(in) -> "MEM_STATIC size_t":
    if MEM_32bits():
        return MEM_swap32(in)
    else:
        return MEM_swap64(in)

# === Little endian r/w ===

def MEM_readLE16(memPtr) -> "MEM_STATIC U16":
    if MEM_isLittleEndian():
        return MEM_read16(memPtr)
    else:
        p = memPtr
        return (p[0] + (p[1]<<8))

def MEM_writeLE16(memPtr, val) -> "MEM_STATIC void":
    if MEM_isLittleEndian():
        MEM_write16(memPtr, val)
    else:
        p = memPtr
        p[0] = val
        p[1] = (val>>8)

def MEM_readLE24(memPtr) -> "MEM_STATIC U32":
    return MEM_readLE16(memPtr) + (((memPtr)[2]) << 16)

def MEM_writeLE24(memPtr, val) -> "MEM_STATIC void":
    MEM_writeLE16(memPtr, val)
    (memPtr)[2] = (val>>16)

def MEM_readLE32(memPtr) -> "MEM_STATIC U32":
    if MEM_isLittleEndian():
        return MEM_read32(memPtr)
    else:
        return MEM_swap32(MEM_read32(memPtr))

def MEM_writeLE32(memPtr, val32) -> "MEM_STATIC void":
    if MEM_isLittleEndian():
        MEM_write32(memPtr, val32)
    else:
        MEM_write32(memPtr, MEM_swap32(val32))

def MEM_readLE64(memPtr) -> "MEM_STATIC U64":
    if MEM_isLittleEndian():
        return MEM_read64(memPtr)
    else:
        return MEM_swap64(MEM_read64(memPtr))

def MEM_writeLE64(memPtr, val64) -> "MEM_STATIC void":
    if MEM_isLittleEndian():
        MEM_write64(memPtr, val64)
    else:
        MEM_write64(memPtr, MEM_swap64(val64))

def MEM_readLEST(memPtr) -> "MEM_STATIC size_t":
    if MEM_32bits():
        return MEM_readLE32(memPtr)
    else:
        return MEM_readLE64(memPtr)

def MEM_writeLEST(memPtr, val) -> "MEM_STATIC void":
    if MEM_32bits():
        MEM_writeLE32(memPtr, val)
    else:
        MEM_writeLE64(memPtr, val)

# === Big endian r/w ===

def MEM_readBE32(memPtr) -> "MEM_STATIC U32":
    if MEM_isLittleEndian():
        return MEM_swap32(MEM_read32(memPtr))
    else:
        return MEM_read32(memPtr)

def MEM_writeBE32(memPtr, val32) -> "MEM_STATIC void":
    if MEM_isLittleEndian():
        MEM_write32(memPtr, MEM_swap32(val32))
    else:
        MEM_write32(memPtr, val32)

def MEM_readBE64(memPtr) -> "MEM_STATIC U64":
    if MEM_isLittleEndian():
        return MEM_swap64(MEM_read64(memPtr))
    else:
        return MEM_read64(memPtr)

def MEM_writeBE64(memPtr, val64) -> "MEM_STATIC void":
    if MEM_isLittleEndian():
        MEM_write64(memPtr, MEM_swap64(val64))
    else:
        MEM_write64(memPtr, val64)

def MEM_readBEST(memPtr) -> "MEM_STATIC size_t":
    if MEM_32bits():
        return MEM_readBE32(memPtr)
    else:
        return MEM_readBE64(memPtr)

def MEM_writeBEST(memPtr, val) -> "MEM_STATIC void":
    if MEM_32bits():
        MEM_writeBE32(memPtr, val)
    else:
        MEM_writeBE64(memPtr, val)

# code only tested on 32 and 64 bits systems
def MEM_check() -> "MEM_STATIC void":
    DEBUG_STATIC_ASSERT((len(size_t)==4) or (len(size_t)==8))

# #endif /* MEM_H_MODULE */
