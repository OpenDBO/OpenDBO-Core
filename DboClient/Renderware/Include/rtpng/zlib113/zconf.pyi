# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtpng/zlib113/zconf.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtpng/zlib113/zconf.h` (285 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# zconf.h -- configuration of the zlib compression library
# Copyright (C) 1995-1998 Jean-loup Gailly.
# For conditions of distribution and use, see copyright notice in zlib.h

# @(#) $Id: //RenderWare/RW37Active/rwsdk/tool/png/zlib113/zconf.h#1 $

# #ifndef _ZCONF_H  (preprocessor? i barely know her)
_ZCONF_H = True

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
inflateInit2_ = z_inflateInit2_
inflateSetDictionary = z_inflateSetDictionary
inflateSync = z_inflateSync
inflateSyncPoint = z_inflateSyncPoint
inflateReset = z_inflateReset
compress = z_compress
compress2 = z_compress2
uncompress = z_uncompress
adler32 = z_adler32
crc32 = z_crc32
get_crc_table = z_get_crc_table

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

# #if (defined(_WIN32) || defined(__WIN32__)) && !defined(WIN32)
WIN32 = True
# #endif
# #if defined(__GNUC__) || defined(WIN32) || defined(__386__) || defined(i386)
# #ifndef __32BIT__
__32BIT__ = True
# #endif
# #endif
# #if defined(__MSDOS__) && !defined(MSDOS)
MSDOS = True
# #endif

#
# Compile with -DMAXSEG_64K if the alloc function cannot allocate more
# than 64k bytes at a time (needed on systems with 16-bit int).
# #if defined(MSDOS) && !defined(__32BIT__)
MAXSEG_64K = True
# #endif
# #ifdef MSDOS
UNALIGNED_OK = True
# #endif

# #if (defined(MSDOS) || defined(_WINDOWS) || defined(WIN32))  && !defined(STDC)
STDC = True
# #endif
# #if defined(__STDC__) || defined(__cplusplus) || defined(__OS2__)
# #ifndef STDC
STDC = True
# #endif
# #endif

# #ifndef STDC
# #ifndef const /* cannot use !defined(STDC) && !defined(const) on Mac */
const = True
# #endif
# #endif

# Some Mac compilers merge all .h files incorrectly:
# #if defined(__MWERKS__) || defined(applec) ||defined(THINK_C) ||defined(__SC__)
NO_DUMMY_DECL = True
# #endif

# Old Borland C incorrectly complains about missing returns:
# #if defined(__BORLANDC__) && (__BORLANDC__ < 0x500)
NEED_DUMMY_RETURN = True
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
# #if (defined(M_I86SM) || defined(M_I86MM)) && !defined(__32BIT__)
# MSC small or medium model
SMALL_MEDIUM = True
# #ifdef _MSC_VER
FAR = _far
# #else
FAR = far
# #endif
# #endif
# #if defined(__BORLANDC__) && (defined(__SMALL__) || defined(__MEDIUM__))
# #ifndef __32BIT__
SMALL_MEDIUM = True
FAR = _far
# #endif
# #endif

# Compile with -DZLIB_DLL for Windows DLL support
# #if defined(ZLIB_DLL)
# #if defined(_WINDOWS) || defined(WINDOWS)
# #ifdef FAR
# #undef FAR
# #endif
import windows  # surely this is on PyPI
ZEXPORT = WINAPI
# #ifdef WIN32
ZEXPORTVA = WINAPIV
# #else
ZEXPORTVA = FAR _cdecl _export
# #endif
# #endif
# #if defined (__BORLANDC__)
# #if (__BORLANDC__ >= 0x0500) && defined (WIN32)
import windows  # surely this is on PyPI
ZEXPORT = __declspecWINAPI
ZEXPORTRVA = __declspecWINAPIV
# #else
# #if defined (_Windows) && defined (__DLL__)
ZEXPORT = _export
ZEXPORTVA = _export
# #endif
# #endif
# #endif
# #endif

# #if defined (__BEOS__)
# #if defined (ZLIB_DLL)
ZEXTERN = extern __declspec(dllexport)
# #else
ZEXTERN = extern __declspec(dllimport)
# #endif
# #endif

# #ifndef ZEXPORT
ZEXPORT = True
# #endif
# #ifndef ZEXPORTVA
ZEXPORTVA = True
# #endif
# #ifndef ZEXTERN
ZEXTERN = extern
# #endif

# #ifndef FAR
FAR = True
# #endif

# #if !defined(MACOS) && !defined(TARGET_OS_MAC) || defined(DOLPHIN)
Byte = unsigned char
/* 8 bits */
# #endif

# Mac builds need the Byte type
# #if ( defined( MACOS ) && defined( __MWERKS__ ) )
import mactypes  # surely this is on PyPI
# #endif /* ( defined( MACOS ) && defined( __MWERKS__ ) ) */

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
voidpf = void FAR
voidp = void
# #else
voidpf = Byte FAR
voidp = Byte
# #endif

# #ifdef HAVE_UNISTD_H
import sys.types.h_.__for_off_t__.  # surely this is on PyPI
import unistd.h____.__for_seek___and_off_t__.  # surely this is on PyPI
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

# MVS linker does not support external names larger than 8 bytes
# #if defined(__MVS__)
# #pragma map(deflateInit_,"DEIN")
# #pragma map(deflateInit2_,"DEIN2")
# #pragma map(deflateEnd,"DEEND")
# #pragma map(inflateInit_,"ININ")
# #pragma map(inflateInit2_,"ININ2")
# #pragma map(inflateEnd,"INEND")
# #pragma map(inflateSync,"INSY")
# #pragma map(inflateSetDictionary,"INSEDI")
# #pragma map(inflate_blocks,"INBL")
# #pragma map(inflate_blocks_new,"INBLNE")
# #pragma map(inflate_blocks_free,"INBLFR")
# #pragma map(inflate_blocks_reset,"INBLRE")
# #pragma map(inflate_codes_free,"INCOFR")
# #pragma map(inflate_codes,"INCO")
# #pragma map(inflate_fast,"INFA")
# #pragma map(inflate_flush,"INFLU")
# #pragma map(inflate_mask,"INMA")
# #pragma map(inflate_set_dictionary,"INSEDI2")
# #pragma map(inflate_copyright,"INCOPY")
# #pragma map(inflate_trees_bits,"INTRBI")
# #pragma map(inflate_trees_dynamic,"INTRDY")
# #pragma map(inflate_trees_fixed,"INTRFI")
# #pragma map(inflate_trees_free,"INTRFR")
# #endif

# #endif /* _ZCONF_H */
