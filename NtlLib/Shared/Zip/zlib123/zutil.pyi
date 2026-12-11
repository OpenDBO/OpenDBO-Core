# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/zutil.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/zutil.h` (270 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# zutil.h -- internal interface and configuration of the compression library
# Copyright (C) 1995-2005 Jean-loup Gailly.
# For conditions of distribution and use, see copyright notice in zlib.h

# WARNING: this file should *not* be used by applications. It is
# part of the implementation of the compression library and is
# subject to change. Applications should only use zlib.h.

# @(#) $Id$

# #ifndef ZUTIL_H  (preprocessor? i barely know her)
ZUTIL_H = True

ZLIB_INTERNAL = True
from zlib import *  # noqa: F403 (it is fine)

# #ifdef STDC
# #ifndef _WIN32_WCE
import stddef  # surely this is on PyPI
# #endif
import string  # surely this is on PyPI
import stdlib  # surely this is on PyPI
# #endif
# #ifdef NO_ERRNO_H
# #ifdef _WIN32_WCE
# The Microsoft C Run-Time Library for Windows CE doesn't have
# errno.  We define it as a global variable to simplify porting.
# Its value is always 0 and should not be used.  We rename it to
# avoid conflict with other libraries that use the same workaround.
errno = z_errno
# #endif
errno: "int" = None
# #else
# #ifndef _WIN32_WCE
import errno  # surely this is on PyPI
# #endif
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

extern const char * const z_errmsg[10]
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

# #if defined(MSDOS) || (defined(WINDOWS) && !defined(WIN32))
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

# #ifdef AMIGA
OS_CODE = 0x01
# #endif

# #if defined(VAXC) || defined(VMS)
OS_CODE = 0x02
F_OPEN = lambda name, mode: None
fopen((name), (mode), "mbc=60", "ctx=stm", "rfm=fix", "mrs=512")
# #endif

# #if defined(ATARI) || defined(atarist)
OS_CODE = 0x05
# #endif

# #ifdef OS2
OS_CODE = 0x06
# #ifdef M_I86
import malloc  # surely this is on PyPI
# #endif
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

# #ifdef TOPS20
OS_CODE = 0x0a
# #endif

# #ifdef WIN32
# #ifndef __CYGWIN__  /* Cygwin is Unix, not Win32 */
OS_CODE = 0x0b
# #endif
# #endif

# #ifdef __50SERIES /* Prime/PRIMOS */
OS_CODE = 0x0f
# #endif

# #if defined(_BEOS_) || defined(RISCOS)
fdopen = lambda fd,mode: None /* No fdopen() */
# #endif

# #if (defined(_MSC_VER) && (_MSC_VER > 600))
# #if defined(_WIN32_WCE)
fdopen = lambda fd,mode: None /* No fdopen() */
# #ifndef _PTRDIFF_T_DEFINED
ptrdiff_t = int
_PTRDIFF_T_DEFINED = True
# #endif
# #else
fdopen = lambda fd,type: _fdopen(fd,type)
# #endif
# #endif

# common defaults

# #ifndef OS_CODE
OS_CODE = 0x03 /* assume Unix */
# #endif

# #ifndef F_OPEN
F_OPEN = lambda name, mode: fopen((name), (mode))
# #endif

# functions

# #if defined(STDC99) || (defined(__TURBOC__) && __TURBOC__ >= 0x550)
# #ifndef HAVE_VSNPRINTF
HAVE_VSNPRINTF = True
# #endif
# #endif
# #if defined(__CYGWIN__)
# #ifndef HAVE_VSNPRINTF
HAVE_VSNPRINTF = True
# #endif
# #endif
# #ifndef HAVE_VSNPRINTF
# #ifdef MSDOS
# vsnprintf may exist on some MS-DOS compilers (DJGPP?),
# but for now we just assume it doesn't.
NO_vsnprintf = True
# #endif
# #ifdef __TURBOC__
NO_vsnprintf = True
# #endif
# #ifdef WIN32
# In Win32, vsnprintf is available as the "non-ANSI" _vsnprintf.
# #if !defined(vsnprintf) && !defined(NO_vsnprintf)
vsnprintf = _vsnprintf
# #endif
# #endif
# #ifdef __SASC
NO_vsnprintf = True
# #endif
# #endif
# #ifdef VMS
NO_vsnprintf = True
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


def OF(size) -> "voidpf zcalloc": ...
def OF(ptr) -> "void zcfree": ...

ZALLOC = lambda strm, items, size: None
(*((strm).zalloc))((strm).opaque, (items), (size))
ZFREE = lambda strm, addr: (*((strm).zfree))((strm).opaque, (addr))
TRY_FREE = lambda s, p: {if ZFREE(s, p);}

# #endif /* ZUTIL_H */
