# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Zip/zlib123/zconf_in.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Zip/zlib123/zconf.in.h` (333 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# zconf.h -- configuration of the zlib compression library
# Copyright (C) 1995-2005 Jean-loup Gailly.
# For conditions of distribution and use, see copyright notice in zlib.h

# @(#) $Id$

# #ifndef ZCONF_H  (preprocessor? i barely know her)
ZCONF_H = True

#
# If you *really* need a unique prefix for all types and library functions,
# compile with -DZ_PREFIX. The "standard" zlib should be compiled without it.
# #ifdef Z_PREFIX
deflateInit_ = z_deflateInit_
deflate = z_deflate
deflateEnd = z_deflateEnd
inflateInit_ = z_inflateInit_
inflate = z_inflate
inflateEnd = z_inflateEnd
deflateInit2_ = z_deflateInit2_
deflateSetDictionary = z_deflateSetDictionary
deflateCopy = z_deflateCopy
deflateReset = z_deflateReset
deflateParams = z_deflateParams
deflateBound = z_deflateBound
deflatePrime = z_deflatePrime
inflateInit2_ = z_inflateInit2_
inflateSetDictionary = z_inflateSetDictionary
inflateSync = z_inflateSync
inflateSyncPoint = z_inflateSyncPoint
inflateCopy = z_inflateCopy
inflateReset = z_inflateReset
inflateBack = z_inflateBack
inflateBackEnd = z_inflateBackEnd
compress = z_compress
compress2 = z_compress2
compressBound = z_compressBound
uncompress = z_uncompress
adler32 = z_adler32
crc32 = z_crc32
get_crc_table = z_get_crc_table
zError = z_zError

alloc_func = z_alloc_func
free_func = z_free_func
in_func = z_in_func
out_func = z_out_func
Byte = z_Byte
uInt = z_uInt
uLong = z_uLong
Bytef = z_Bytef
charf = z_charf
intf = z_intf
uIntf = z_uIntf
uLongf = z_uLongf
voidpf = z_voidpf
voidp = z_voidp
# #endif

# #if defined(__MSDOS__) && !defined(MSDOS)
MSDOS = True
# #endif
# #if (defined(OS_2) || defined(__OS2__)) && !defined(OS2)
OS2 = True
# #endif
# #if defined(_WINDOWS) && !defined(WINDOWS)
WINDOWS = True
# #endif
# #if defined(_WIN32) || defined(_WIN32_WCE) || defined(__WIN32__)
# #ifndef WIN32
WIN32 = True
# #endif
# #endif
# #if (defined(MSDOS) || defined(OS2) || defined(WINDOWS)) && !defined(WIN32)
# #if !defined(__GNUC__) && !defined(__FLAT__) && !defined(__386__)
# #ifndef SYS16BIT
SYS16BIT = True
# #endif
# #endif
# #endif

#
# Compile with -DMAXSEG_64K if the alloc function cannot allocate more
# than 64k bytes at a time (needed on systems with 16-bit int).
# #ifdef SYS16BIT
MAXSEG_64K = True
# #endif
# #ifdef MSDOS
UNALIGNED_OK = True
# #endif

# #ifdef __STDC_VERSION__
# #ifndef STDC
STDC = True
# #endif
# #if __STDC_VERSION__ >= 199901L
# #ifndef STDC99
STDC99 = True
# #endif
# #endif
# #endif
# #if !defined(STDC) && (defined(__STDC__) || defined(__cplusplus))
STDC = True
# #endif
# #if !defined(STDC) && (defined(__GNUC__) || defined(__BORLANDC__))
STDC = True
# #endif
# #if !defined(STDC) && (defined(MSDOS) || defined(WINDOWS) || defined(WIN32))
STDC = True
# #endif
# #if !defined(STDC) && (defined(OS2) || defined(__HOS_AIX__))
STDC = True
# #endif

# #if defined(__OS400__) && !defined(STDC)    /* iSeries (formerly AS/400). */
STDC = True
# #endif

# #ifndef STDC
# #ifndef const /* cannot use !defined(STDC) && !defined(const) on Mac */
const = /* note: need a more gentle solution here */
# #endif
# #endif

# Some Mac compilers merge all .h files incorrectly:
# #if defined(__MWERKS__)||defined(applec)||defined(THINK_C)||defined(__SC__)
NO_DUMMY_DECL = True
# #endif

# Maximum value for memLevel in deflateInit2
# #ifndef MAX_MEM_LEVEL
# #ifdef MAXSEG_64K
MAX_MEM_LEVEL = 8
# #else
MAX_MEM_LEVEL = 9
# #endif
# #endif

# Maximum value for windowBits in deflateInit2 and inflateInit2.
# WARNING: reducing MAX_WBITS makes minigzip unable to extract .gz files
# created by gzip. (Files created by minigzip can still be extracted by
# gzip.)
# #ifndef MAX_WBITS
MAX_WBITS = 15 /* 32K LZ77 window */
# #endif

# The memory requirements for deflate are (in bytes):
# (1 << (windowBits+2)) +  (1 << (memLevel+9))
# that is: 128K for windowBits=15  +  128K for memLevel = 8  (default values)
# plus a few kilobytes for small objects. For example, if you want to reduce
# the default memory requirements from 256K to 128K, compile with
# make CFLAGS="-O -DMAX_WBITS=14 -DMAX_MEM_LEVEL=7"
# Of course this will generally degrade compression (there's no free lunch).
#
# The memory requirements for inflate are (in bytes) 1 << windowBits
# that is, 32K for windowBits=15 (default value) plus a few kilobytes
# for small objects.

# Type declarations

# #ifndef OF /* function prototypes */
# #ifdef STDC
OF = lambda args: args
# #else
OF = lambda args: ()
# #endif
# #endif

# The following definitions for FAR are needed only for MSDOS mixed
# model programming (small or medium model with some far allocations).
# This was tested only with MSC; for other MSDOS compilers you may have
# to define NO_MEMCPY in zutil.h.  If you don't need the mixed model,
# just define FAR to be empty.
# #ifdef SYS16BIT
# #if defined(M_I86SM) || defined(M_I86MM)
# MSC small or medium model
SMALL_MEDIUM = True
# #ifdef _MSC_VER
FAR = _far
# #else
FAR = far
# #endif
# #endif
# #if (defined(__SMALL__) || defined(__MEDIUM__))
# Turbo C small or medium model
SMALL_MEDIUM = True
# #ifdef __BORLANDC__
FAR = _far
# #else
FAR = far
# #endif
# #endif
# #endif

# #if defined(WINDOWS) || defined(WIN32)
# If building or using zlib as a DLL, define ZLIB_DLL.
# This is not mandatory, but it offers a little performance increase.
# #ifdef ZLIB_DLL
# #if defined(WIN32) && (!defined(__BORLANDC__) || (__BORLANDC__ >= 0x500))
# #ifdef ZLIB_INTERNAL
ZEXTERN = extern __declspec(dllexport)
# #else
ZEXTERN = extern __declspec(dllimport)
# #endif
# #endif
# #endif  /* ZLIB_DLL */
# If building or using zlib with the WINAPI/WINAPIV calling convention,
# define ZLIB_WINAPI.
# Caution: the standard ZLIB1.DLL is NOT compiled using ZLIB_WINAPI.
# #ifdef ZLIB_WINAPI
# #ifdef FAR
# #undef FAR
# #endif
import windows  # surely this is on PyPI
# No need for _export, use ZLIB.DEF instead.
# For complete Windows compatibility, use WINAPI, not __stdcall.
ZEXPORT = WINAPI
# #ifdef WIN32
ZEXPORTVA = WINAPIV
# #else
ZEXPORTVA = FAR CDECL
# #endif
# #endif
# #endif

# #if defined (__BEOS__)
# #ifdef ZLIB_DLL
# #ifdef ZLIB_INTERNAL
ZEXPORT = __declspec(dllexport)
ZEXPORTVA = __declspec(dllexport)
# #else
ZEXPORT = __declspec(dllimport)
ZEXPORTVA = __declspec(dllimport)
# #endif
# #endif
# #endif

# #ifndef ZEXTERN
ZEXTERN = extern
# #endif
# #ifndef ZEXPORT
ZEXPORT = True
# #endif
# #ifndef ZEXPORTVA
ZEXPORTVA = True
# #endif

# #ifndef FAR
FAR = True
# #endif

# #if !defined(__MACTYPES__)
Byte = unsigned char
/* 8 bits */
# #endif
uInt = unsigned int
/* 16 bits or more */
uLong = unsigned long
/* 32 bits or more */

# #ifdef SMALL_MEDIUM
# Borland C/C++ and some old MSC versions ignore FAR inside typedef
Bytef = Byte FAR
# #else
Bytef = Byte FAR
# #endif
charf = char FAR
intf = int FAR
uIntf = uInt FAR
uLongf = uLong FAR

# #ifdef STDC
voidpc = void const
voidpf = void FAR
voidp = void
# #else
voidpc = Byte const
voidpf = Byte FAR
voidp = Byte
# #endif

# #if 0           /* HAVE_UNISTD_H -- this line is updated by ./configure */
import sys.types.h_.__for_off_t__.  # surely this is on PyPI
import unistd.h____.__for_seek___and_off_t__.  # surely this is on PyPI
# #ifdef VMS
import unixio.h___.__for_off_t__.  # surely this is on PyPI
# #endif
z_off_t = off_t
# #endif
# #ifndef SEEK_SET
SEEK_SET = 0 /* Seek from beginning of file. */
SEEK_CUR = 1 /* Seek from current position. */
SEEK_END = 2 /* Set file pointer to EOF plus "offset" */
# #endif
# #ifndef z_off_t
z_off_t = long
# #endif

# #if defined(__OS400__)
NO_vsnprintf = True
# #endif

# #if defined(__MVS__)
NO_vsnprintf = True
# #ifdef FAR
# #undef FAR
# #endif
# #endif

# MVS linker does not support external names larger than 8 bytes
# #if defined(__MVS__)
# #pragma map(deflateInit_,"DEIN")
# #pragma map(deflateInit2_,"DEIN2")
# #pragma map(deflateEnd,"DEEND")
# #pragma map(deflateBound,"DEBND")
# #pragma map(inflateInit_,"ININ")
# #pragma map(inflateInit2_,"ININ2")
# #pragma map(inflateEnd,"INEND")
# #pragma map(inflateSync,"INSY")
# #pragma map(inflateSetDictionary,"INSEDI")
# #pragma map(compressBound,"CMBND")
# #pragma map(inflate_table,"INTABL")
# #pragma map(inflate_fast,"INFA")
# #pragma map(inflate_copyright,"INCOPY")
# #endif

# #endif /* ZCONF_H */
