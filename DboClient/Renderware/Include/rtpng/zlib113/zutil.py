# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/zlib113/zutil.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtpng/zlib113/zutil.c` (226 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# zutil.c -- target dependent utility functions for the compression library
# Copyright (C) 1995-1998 Jean-loup Gailly.
# For conditions of distribution and use, see copyright notice in zlib.h

# @(#) $Id: //RenderWare/RW37Active/rwsdk/tool/png/zlib113/zutil.c#1 $

from zutil import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class internal_state:
    self.dummy: "int" = None

# #ifndef STDC  (preprocessor? i barely know her)
def OF(int) -> "void exit": ...
# #endif

z_errmsg = [  # initializer list, now a list
    "need dictionary", /* Z_NEED_DICT 2 */,
    "stream end", /* Z_STREAM_END 1 */,
    "", /* Z_OK 0 */,
    "file error", /* Z_ERRNO (-1) */,
    "stream error", /* Z_STREAM_ERROR (-2) */,
    "data error", /* Z_DATA_ERROR (-3) */,
    "insufficient memory", /* Z_MEM_ERROR (-4) */,
    "buffer error", /* Z_BUF_ERROR (-5) */,
    "incompatible version",/* Z_VERSION_ERROR (-6) */,
    ""],


    def zlibVersion() -> "char * ZEXPORT":
        return ZLIB_VERSION

    # #ifdef DEBUG

    # #ifndef verbose
    verbose = 0
    # #endif
    int z_verbose = verbose,

    def z_error(m) -> None:
        char *m,
        fprintf(stderr, "%s\n", m)
        exit(1)
    # #endif

    # exported to allow conversion of error code to string for compress() and
    # uncompress()
    def zError(err) -> "char * ZEXPORT":
        int err,
        return ERR_MSG(err)


    # #ifndef HAVE_MEMCPY

    def zmemcpy(dest, source, len) -> None:
        Bytef* dest,
        const Bytef* source,
        uInt len,
        if len == 0:
            return
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            *dest += 1 = *source += 1
            /* ??? to be unrolled */
        if not (len -= 1 != 0): break  # end of do-while

    def zmemcmp(s1, s2, len) -> "int":
        const Bytef* s1,
        const Bytef* s2,
        uInt len,
        j: "uInt" = None

        for j in range(0, len):
            if s1[j] != s2[j]:
                return 2*(s1[j] > s2[j])-1
        return 0

    def zmemzero(dest, len) -> None:
        Bytef* dest,
        uInt len,
        if len == 0:
            return
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            *dest += 1 = 0
            /* ??? to be unrolled */
        if not (len -= 1 != 0): break  # end of do-while
    # #endif

    # #ifdef __TURBOC__
    # #if (defined( __BORLANDC__) || !defined(SMALL_MEDIUM)) && !defined(__32BIT__)
    # Small and medium model in Turbo C are for now limited to near allocation
    # with reduced MAX_WBITS and MAX_MEM_LEVEL
    MY_ZCALLOC = True

    # Turbo C malloc() does not allow dynamic allocation of 64K bytes
    # and farmalloc(64K) returns a pointer with an offset of 8, so we
    # must fix the pointer. Warning: the pointer must be put back to its
    # original form in order to free it, use zcfree().

    MAX_PTR = 10
    # 10*64K = 640K

    local int next_ptr = 0,

    @dataclass  # was a struct
    class ptr_table_s:
        self.org_ptr: "voidpf" = None
        self.new_ptr: "voidpf" = None

    local ptr_table table[MAX_PTR],
    # This table is used to remember the original form of pointers
    # to large buffers (64K). Such pointers are normalized with a zero offset.
    # Since MSDOS is not a preemptive multitasking OS, this table is not
    # protected from concurrent access. This hack doesn't work anyway on
    # a protected system like OS/2. Use Microsoft C instead.

    def zcalloc(opaque, items, size) -> "voidpf":
        buf = opaque
        /* just to make some compilers happy */
        bsize = items*size

        # If we allocate less than 65520 bytes, we assume that farmalloc
        # will return a usable pointer which doesn't have to be normalized.
        if bsize < 65520:
            buf = farmalloc(bsize)
            if *(ush*)&buf != 0:
                return buf
        else:
            buf = farmalloc(bsize + 16)
        if buf == None or next_ptr >= MAX_PTR:
            return None
        table[next_ptr].org_ptr = buf

        # Normalize the pointer to seg:0
        *((ush*)&buf+1) += ((buf-0) + 15) >> 4
        *(ush*)&buf = 0
        table[next_ptr += 1].new_ptr = buf
        return buf

    def zcfree(opaque, ptr) -> None:
        n: "int" = None
        if *(ush*)&ptr != 0:
            { /* object < 64K */
        farfree(ptr)
        return
    # Find the original pointer
    for n in range(0, next_ptr):
        if ptr != table[n].new_ptr:
            continue

        farfree(table[n].org_ptr)
        while n += 1 < next_ptr:
            table[n-1] = table[n]
        next_ptr -= 1
        return
    ptr = opaque; /* just to make some compilers happy */,
    Assert(0, "zcfree: ptr not found"),
    ]
# #endif
# #endif /* __TURBOC__ */


# #if defined(M_I86) && !defined(__32BIT__)
# Microsoft C in 16-bit mode

MY_ZCALLOC = True

# #if (!defined(_MSC_VER) || (_MSC_VER <= 600))
_halloc = halloc
_hfree = hfree
# #endif

def zcalloc(opaque, items, size) -> "voidpf":
    if opaque:
        opaque = 0
        /* to make compiler happy */
    return _halloc(items, size)

def zcfree(opaque, ptr) -> None:
    if opaque:
        opaque = 0
        /* to make compiler happy */
    _hfree(ptr)

# #endif /* MSC */


# #ifndef MY_ZCALLOC /* Any system without a special alloc function */

# #ifndef STDC
def OF(size) -> "voidp calloc": ...
def OF(ptr) -> "void free": ...
# #endif

def zcalloc(opaque, items, size) -> "voidpf":
    opaque: "voidpf" = None
items: "unsigned" = None
size: "unsigned" = None
    if opaque:
        items += size - size
        /* make compiler happy */
    return calloc(items, size)

def zcfree(opaque, ptr) -> None:
    opaque: "voidpf" = None
ptr: "voidpf" = None
    free(ptr)
    if opaque:
        return
        /* make compiler happy */

# #endif /* MY_ZCALLOC */
