# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/zlib113/zutil.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtpng/zlib113/zutil.h` (226 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# zutil.h -- internal interface and configuration of the compression library
# Copyright (C) 1995-1998 Jean-loup Gailly.
# For conditions of distribution and use, see copyright notice in zlib.h

# WARNING: this file should *not* be used by applications. It is
# part of the implementation of the compression library and is
# subject to change. Applications should only use zlib.h.

# @(#) $Id: //RenderWare/RW37Active/rwsdk/tool/png/zlib113/zutil.h#1 $

# #ifndef _Z_UTIL_H  (preprocessor? i barely know her)
_Z_UTIL_H = True

from zlib import *  # noqa: F403 (it is fine)

# #ifdef STDC
import stddef  # surely this is on PyPI
import string  # surely this is on PyPI
import stdlib  # surely this is on PyPI
# #endif
# #ifdef NO_ERRNO_H
errno: "int" = None
# #else
import errno  # surely this is on PyPI
# #endif

# #ifndef local
local = static
# #endif
# compile with -Dlocal if your debugger can't find static symbols

uch = unsigned char
uchf = uch FAR
ush = unsigned short
ushf = ush FAR
ulg = unsigned long

z_errmsg = [None] * 10  # was char[10]
/* indexed by 2-zlib_error */
# (size given to avoid silly warnings with Visual C++)

ERR_MSG = lambda err: z_errmsg[Z_NEED_DICT-(err)]

ERR_RETURN = lambda strm,err: None
return (strm.msg = ERR_MSG(err), (err))
# To be used only when the state is known to be valid

# common constants

# #ifndef DEF_WBITS
DEF_WBITS = MAX_WBITS
# #endif
# default windowBits for decompression. MAX_WBITS is for compression only

# #if MAX_MEM_LEVEL >= 8
DEF_MEM_LEVEL = 8
# #else
DEF_MEM_LEVEL = MAX_MEM_LEVEL
# #endif
# default memLevel

STORED_BLOCK = 0
STATIC_TREES = 1
DYN_TREES = 2
# The three kinds of block type

MIN_MATCH = 3
MAX_MATCH = 258
# The minimum and maximum match lengths

PRESET_DICT = 0x20 /* preset dictionary flag in zlib header */

# target dependencies

# #ifdef MSDOS
OS_CODE = 0x00
# #if defined(__TURBOC__) || defined(__BORLANDC__)
# #if(__STDC__ == 1) && (defined(__LARGE__) || defined(__COMPACT__))
# Allow compilation with ANSI keywords only enabled
def farfree(block) -> "void _Cdecl": ...
def farmalloc(nbytes) -> "void *_Cdecl": ...
# #else
import alloc  # surely this is on PyPI
# #endif
# #else /* MSC or DJGPP */
import malloc  # surely this is on PyPI
# #endif
# #endif

# #ifdef OS2
OS_CODE = 0x06
# #endif

# #ifdef WIN32 /* Window 95 & Windows NT */
OS_CODE = 0x0b
# #endif

# #if defined(VAXC) || defined(VMS)
OS_CODE = 0x02
F_OPEN = lambda name, mode: None
fopen((name), (mode), "mbc=60", "ctx=stm", "rfm=fix", "mrs=512")
# #endif

# #ifdef AMIGA
OS_CODE = 0x01
# #endif

# #if defined(ATARI) || defined(atarist)
OS_CODE = 0x05
# #endif

# #if defined(MACOS) || defined(TARGET_OS_MAC)
OS_CODE = 0x07
# #if defined(__MWERKS__) && __dest_os != __be_os && __dest_os != __win32_os
import unix.h_.__for_fdopen__.  # surely this is on PyPI
# #else
# #ifndef fdopen
fdopen = lambda fd,mode: None /* No fdopen() */
# #endif
# #endif
# #endif

# #ifdef __50SERIES /* Prime/PRIMOS */
OS_CODE = 0x0F
# #endif

# #ifdef TOPS20
OS_CODE = 0x0a
# #endif

# #if defined(_BEOS_) || defined(RISCOS)
fdopen = lambda fd,mode: None /* No fdopen() */
# #endif

# #if (defined(_MSC_VER) && (_MSC_VER > 600))
# #ifndef fdopen
fdopen = lambda fd,type: _fdopen(fd,type)
# #endif
# #endif

# Common defaults

# #ifndef OS_CODE
OS_CODE = 0x03 /* assume Unix */
# #endif

# #ifndef F_OPEN
# #ifndef DOLPHIN
F_OPEN = lambda name, mode: fopen((name), (mode))
# #else
F_OPEN = lambda name, mode: None
# #endif
# #endif

# functions

# #ifdef HAVE_STRERROR
def OF(int) -> "char *strerror": ...
zstrerror = lambda errnum: strerror(errnum)
# #else
zstrerror = lambda errnum: ""
# #endif

# #if defined(pyr)
NO_MEMCPY = True
# #endif
# #if defined(SMALL_MEDIUM) && !defined(_MSC_VER) && !defined(__SC__)
# Use our own functions for small and medium model with MSC <= 5.0.
# You may have to use the same strategy for Borland C (untested).
# The __SC__ check is for Symantec.
NO_MEMCPY = True
# #endif
# #if defined(STDC) && !defined(HAVE_MEMCPY) && !defined(NO_MEMCPY)
HAVE_MEMCPY = True
# #endif
# #ifdef HAVE_MEMCPY
# #ifdef SMALL_MEDIUM /* MSDOS small or medium model */
zmemcpy = _fmemcpy
zmemcmp = _fmemcmp
zmemzero = lambda dest, len: _fmemset(dest, 0, len)
# #else
zmemcpy = memcpy
zmemcmp = memcmp
zmemzero = lambda dest, len: memset(dest, 0, len)
# #endif
# #else
def OF(len) -> "void zmemcpy": ...
def OF(len) -> "int zmemcmp": ...
def OF(len) -> "void zmemzero": ...
# #endif

# Diagnostic functions
# #ifdef DEBUG
import stdio  # surely this is on PyPI
z_verbose: "int" = None
def OF(m) -> "void z_error": ...
Assert = lambda cond,msg: {if(not (cond)) z_error(msg);}
Trace = lambda x: {if (z_verbose>=0) fprintf x ;}
Tracev = lambda x: {if (z_verbose>0) fprintf x ;}
Tracevv = lambda x: {if (z_verbose>1) fprintf x ;}
Tracec = lambda c,x: {if (z_verbose>0 and (c)) fprintf x ;}
Tracecv = lambda c,x: {if (z_verbose>1 and (c)) fprintf x ;}
# #else
Assert = lambda cond,msg: None
Trace = lambda x: None
Tracev = lambda x: None
Tracevv = lambda x: None
Tracec = lambda c,x: None
Tracecv = lambda c,x: None
# #endif


# typedef uLong (ZEXPORT *check_func) OF((uLong check, const Bytef *buf, uInt len))
def OF(size) -> "voidpf zcalloc": ...
def OF(ptr) -> "void zcfree": ...

ZALLOC = lambda strm, items, size: None
(*((strm).zalloc))((strm).opaque, (items), (size))
ZFREE = lambda strm, addr: (*((strm).zfree))((strm).opaque, (addr))
TRY_FREE = lambda s, p: {if ZFREE(s, p);}

# #endif /* _Z_UTIL_H */
