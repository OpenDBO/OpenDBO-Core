# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tiffiop.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tiffiop.h` (360 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tiffiop.h#1 $

#
# Copyright (c) 1988-1997 Sam Leffler
# Copyright (c) 1991-1997 Silicon Graphics, Inc.
#
# Permission to use, copy, modify, distribute, and sell this software and
# its documentation for any purpose is hereby granted without fee, provided
# that (i) the above copyright notices and this permission notice appear in
# all copies of the software and related documentation, and (ii) the names of
# Sam Leffler and Silicon Graphics may not be used in any advertising or
# publicity relating to the software without the specific, prior written
# permission of Sam Leffler and Silicon Graphics.
#
# THE SOFTWARE IS PROVIDED "AS-IS" AND WITHOUT WARRANTY OF ANY KIND,
# EXPRESS, IMPLIED OR OTHERWISE, INCLUDING WITHOUT LIMITATION, ANY
# WARRANTY OF MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE.
#
# IN NO EVENT SHALL SAM LEFFLER OR SILICON GRAPHICS BE LIABLE FOR
# ANY SPECIAL, INCIDENTAL, INDIRECT OR CONSEQUENTIAL DAMAGES OF ANY KIND,
# OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS,
# WHETHER OR NOT ADVISED OF THE POSSIBILITY OF DAMAGE, AND ON ANY THEORY OF
# LIABILITY, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE
# OF THIS SOFTWARE.

# #ifndef _TIFFIOP_  (preprocessor? i barely know her)
_TIFFIOP_ = True

#
# ``Library-private'' definitions.

import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI
import math  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI
import rwcore  # surely this is on PyPI
import rttiff  # surely this is on PyPI
#
# UNIX systems should run the configure script to generate
# a port.h file that reflects the system capabilities.
# Doing this obviates all the dreck done in tiffcomp.h.

# #if (defined(_MSC_VER))

# #if !defined(u_long)
u_long = unsigned long
u_short = unsigned short
u_char = unsigned char
u_int = unsigned int
# #endif

import math  # surely this is on PyPI
#
# Keep true calls to these functions since
# some x86 runtime libraries do not support _CIpow() etc
# #pragma function( acos, asin, cosh, fmod, pow, sinh , tanh )

# Avoid _ftol() calls for MW/CW x86 runtime compatibility

int: "__inline" = None
def IntFromFloat(x):
    savemode: "short" = None
    workmode: "short" = None
    res: "int" = None

    # #if defined(_MSC_VER) && !defined(_M_X64)
    _asm
        savemode: "fnstcw" = None
        get fpu mode
        fld dword ptr[x]
        load rwreal x

        mov ax,savemode
        put fpu mode in register
        or ah,0ch
        or-in truncate mode

        mov workmode,ax
        make ready to set fpu mode
        workmode: "fldcw" = None
        set fpu to truncate mode
        fistp dword ptr[res]
        store the integer result
        savemode: "fldcw" = None
        restore fpu mode
    # #else
    # x64: use intrinsics or standard conversion
    res = x
    # #endif

    return res
IntFromFloatMacro = lambda x: IntFromFloat(x)
# #endif /* (defined(_MSC_VER)) */

# #if (!defined(IntFromFloatMacro))
IntFromFloatMacro = lambda x: None
((x))
# #endif /* (!defined(IntFromFloatMacro)) */

# #if ((!defined(__R5900__)) && (defined(unix) || defined(__unix)))
from port import *  # noqa: F403 (it is fine)
from tiffconf import *  # noqa: F403 (it is fine)
# #else
from tiffconf import *  # noqa: F403 (it is fine)
from tiffcomp import *  # noqa: F403 (it is fine)
# #endif

# We need to stop a bunch of typedefs coming out of eekernel.h
# #ifdef __R5900__
import sys.types  # surely this is on PyPI
# PC centric source assumes that this is 32 bit! However, some of the
# source uses unsigned long directly, so we have to here. It doesn't
# seem to cause any problems, though I'd be inclined to clean up all
# the missmatches if problems emerge
u_long = unsigned long
u_int = unsigned int
u_short = unsigned short
u_char = unsigned char
# #endif /* __R5900__ */

from tiffio import *  # noqa: F403 (it is fine)
from tif_dir import *  # noqa: F403 (it is fine)

# #ifndef TRUE
TRUE = 1
FALSE = 0
# #endif

#
# Typedefs for ``method pointers'' used internally.
tidataval_t = unsigned char
/* internal image data value type */
tidata_t = tidataval_t
/* reference to internal image data */

# typedef	void (*TIFFVoidMethod)(TIFF*)
# typedef	int (*TIFFBoolMethod)(TIFF*)
# typedef	int (*TIFFPreMethod)(TIFF*, tsample_t)
# typedef	int (*TIFFCodeMethod)(TIFF*, tidata_t, tsize_t, tsample_t)
# typedef	int (*TIFFSeekMethod)(TIFF*, uint32)
# typedef	void (*TIFFPostMethod)(TIFF*, tidata_t, tsize_t)
# typedef	int (*TIFFVSetMethod)(TIFF*, ttag_t, va_list)
# typedef	int (*TIFFVGetMethod)(TIFF*, ttag_t, va_list)
# typedef	void (*TIFFPrintMethod)(TIFF*, FILE*, long)
# typedef	uint32 (*TIFFStripMethod)(TIFF*, uint32)
# typedef	void (*TIFFTileMethod)(TIFF*, uint32*, uint32*)

@dataclass  # was a struct
class tiff:
    self.tif_name: "char" = None
    /* name of open file */
    self.tif_fd: "int" = None
    /* open file descriptor */
    int tif_mode; /* open mode (O_*) */
    self.tif_flags: "uint32" = None
    TIFF_FILLORDER = 0x0003 /* natural bit fill order for machine */
    TIFF_DIRTYHEADER = 0x0004 /* header must be written on close */
    TIFF_DIRTYDIRECT = 0x0008 /* current directory must be written */
    TIFF_BUFFERSETUP = 0x0010 /* data buffers setup */
    TIFF_CODERSETUP = 0x0020 /* encoder/decoder setup done */
    TIFF_BEENWRITING = 0x0040 /* written 1+ scanlines to file */
    TIFF_SWAB = 0x0080 /* byte swap file information */
    TIFF_NOBITREV = 0x0100 /* inhibit bit reversal logic */
    TIFF_MYBUFFER = 0x0200 /* my raw data buffer; free on close */
    TIFF_ISTILED = 0x0400 /* file is tile, not strip- based */
    TIFF_MAPPED = 0x0800 /* file is mapped into memory */
    TIFF_POSTENCODE = 0x1000 /* need call to postencode routine */
    TIFF_INSUBIFD = 0x2000 /* currently writing a subifd */
    TIFF_UPSAMPLED = 0x4000 /* library is doing data up-sampling */
    TIFF_STRIPCHOP = 0x8000 /* enable strip chopping support */
    self.tif_diroff: "toff_t" = None
    /* file offset of current directory */
    self.tif_nextdiroff: "toff_t" = None
    /* file offset of following directory */
    self.tif_dir: "TIFFDirectory" = None
    /* internal rep of current directory */
    self.tif_header: "TIFFHeader" = None
    /* file's header block */
    self.tif_clientdir: "tidata_t" = None
    /* client TIFF directory */
    self.tif_typeshift: "int" = None
    /* data type shift counts */
    self.tif_typemask: "long" = None
    /* data type masks */
    self.tif_row: "uint32" = None
    /* current scanline */
    tdir_t tif_curdir; /* current directory (index) */
    self.tif_curstrip: "tstrip_t" = None
    /* current strip for read/write */
    self.tif_curoff: "toff_t" = None
    /* current offset for read/write */
    self.tif_dataoff: "toff_t" = None
    /* current offset for writing dir */
    # #if SUBIFD_SUPPORT
    self.tif_nsubifd: "uint16" = None
    /* remaining subifds to write */
    self.tif_subifdoff: "toff_t" = None
    /* offset for patching SubIFD link */
    # #endif
    # tiling support
    uint32 tif_col; /* current column (offset by row too) */
    self.tif_curtile: "ttile_t" = None
    /* current tile for read/write */
    self.tif_tilesize: "tsize_t" = None
    /* # of bytes in a tile */
    # compression scheme hooks
    self.tif_setupdecode: "TIFFBoolMethod" = None
    /* called once before predecode */
    self.tif_predecode: "TIFFPreMethod" = None
    /* pre- row/strip/tile decoding */
    self.tif_setupencode: "TIFFBoolMethod" = None
    /* called once before preencode */
    self.tif_preencode: "TIFFPreMethod" = None
    /* pre- row/strip/tile encoding */
    self.tif_postencode: "TIFFBoolMethod" = None
    /* post- row/strip/tile encoding */
    self.tif_decoderow: "TIFFCodeMethod" = None
    /* scanline decoding routine */
    self.tif_encoderow: "TIFFCodeMethod" = None
    /* scanline encoding routine */
    self.tif_decodestrip: "TIFFCodeMethod" = None
    /* strip decoding routine */
    self.tif_encodestrip: "TIFFCodeMethod" = None
    /* strip encoding routine */
    self.tif_decodetile: "TIFFCodeMethod" = None
    /* tile decoding routine */
    self.tif_encodetile: "TIFFCodeMethod" = None
    /* tile encoding routine */
    self.tif_close: "TIFFVoidMethod" = None
    /* cleanup-on-close routine */
    self.tif_seek: "TIFFSeekMethod" = None
    /* position within a strip routine */
    self.tif_cleanup: "TIFFVoidMethod" = None
    /* cleanup state routine */
    self.tif_defstripsize: "TIFFStripMethod" = None
    /* calculate/constrain strip size */
    self.tif_deftilesize: "TIFFTileMethod" = None
    /* calculate/constrain tile size */
    self.tif_data: "tidata_t" = None
    /* compression scheme private data */
    # input/output buffering
    self.tif_scanlinesize: "tsize_t" = None
    /* # of bytes in a scanline */
    self.tif_scanlineskew: "tsize_t" = None
    /* scanline skew for reading strips */
    self.tif_rawdata: "tidata_t" = None
    /* raw data buffer */
    self.tif_rawdatasize: "tsize_t" = None
    /* # of bytes in raw data buffer */
    self.tif_rawcp: "tidata_t" = None
    /* current spot in raw buffer */
    self.tif_rawcc: "tsize_t" = None
    /* bytes unread from raw buffer */
    # memory-mapped file support
    self.tif_base: "tidata_t" = None
    /* base of mapped file */
    toff_t tif_size; /* size of mapped file region (bytes) */
    self.tif_mapproc: "TIFFMapFileProc" = None
    /* map file method */
    self.tif_unmapproc: "TIFFUnmapFileProc" = None
    /* unmap file method */
    # input/output callback methods
    self.tif_clientdata: "thandle_t" = None
    /* callback parameter */
    self.tif_readproc: "TIFFReadWriteProc" = None
    /* read method */
    self.tif_writeproc: "TIFFReadWriteProc" = None
    /* write method */
    self.tif_seekproc: "TIFFSeekProc" = None
    /* lseek method */
    self.tif_closeproc: "TIFFCloseProc" = None
    /* close method */
    self.tif_sizeproc: "TIFFSizeProc" = None
    /* filesize method */
    # post-decoding support
    self.tif_postdecode: "TIFFPostMethod" = None
    /* post decoding routine */
    # tag support
    self.tif_fieldinfo: "TIFFFieldInfo" = None
    /* sorted table of registered tags */
    self.tif_nfields: "int" = None
    /* # entries in registered tag table */
    self.tif_vsetfield: "TIFFVSetMethod" = None
    /* tag set routine */
    self.tif_vgetfield: "TIFFVGetMethod" = None
    /* tag get routine */
    self.tif_printdir: "TIFFPrintMethod" = None
    /* directory print routine */

isPseudoTag = lambda t: (t > 0xffff) /* is tag value normal or pseudo */

isTiled = lambda tif: (((tif).tif_flags & TIFF_ISTILED) != 0)
isMapped = lambda tif: (((tif).tif_flags & TIFF_MAPPED) != 0)
isFillOrder = lambda tif, o: (((tif).tif_flags & (o)) != 0)
isUpSampled = lambda tif: (((tif).tif_flags & TIFF_UPSAMPLED) != 0)
TIFFReadFile = lambda tif, buf, size: None
((*(tif).tif_readproc)((tif).tif_clientdata,buf,size))
TIFFWriteFile = lambda tif, buf, size: None
((*(tif).tif_writeproc)((tif).tif_clientdata,buf,size))
TIFFSeekFile = lambda tif, off, whence: None
((*(tif).tif_seekproc)((tif).tif_clientdata,(off),whence))
TIFFCloseFile = lambda tif: None
((*(tif).tif_closeproc)((tif).tif_clientdata))
TIFFGetFileSize = lambda tif: None
((*(tif).tif_sizeproc)((tif).tif_clientdata))
TIFFMapFileContents = lambda tif, paddr, psize: None
((*(tif).tif_mapproc)((tif).tif_clientdata,paddr,psize))
TIFFUnmapFileContents = lambda tif, addr, size: None
((*(tif).tif_unmapproc)((tif).tif_clientdata,addr,size))

#
# Default Read/Seek/Write definitions.
# #ifndef ReadOK
ReadOK = lambda tif, buf, size: None
(TIFFReadFile(tif, buf, (size)) == (size))
# #endif
# #ifndef SeekOK
SeekOK = lambda tif, off: None
(TIFFSeekFile(tif, off, SEEK_SET) == off)
# #endif
# #ifndef WriteOK
WriteOK = lambda tif, buf, size: None
(TIFFWriteFile(tif, buf, size) == size)
# #endif

# NB: the uint32 casts are to silence certain ANSI-C compilers
TIFFhowmany = lambda x, y: ((((x))+(((y))-1))/((y)))
TIFFroundup = lambda x, y: (TIFFhowmany(x,y)*((y)))

# #if defined(__cplusplus)
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif
    extern int _TIFFgetMode(const char*, const char*)
    extern int _TIFFNoRowEncode(TIFF*, tidata_t, tsize_t, tsample_t)
    extern int _TIFFNoStripEncode(TIFF*, tidata_t, tsize_t, tsample_t)
    extern int _TIFFNoTileEncode(TIFF*, tidata_t, tsize_t, tsample_t)
    extern int _TIFFNoRowDecode(TIFF*, tidata_t, tsize_t, tsample_t)
    extern int _TIFFNoStripDecode(TIFF*, tidata_t, tsize_t, tsample_t)
    extern int _TIFFNoTileDecode(TIFF*, tidata_t, tsize_t, tsample_t)
    extern void _TIFFNoPostDecode(TIFF*, tidata_t, tsize_t)
    extern int _TIFFNoPreCode (TIFF*, tsample_t)
    extern int _TIFFNoSeek(TIFF*, uint32)
    extern void _TIFFSwab16BitData(TIFF*, tidata_t, tsize_t)
    extern void _TIFFSwab32BitData(TIFF*, tidata_t, tsize_t)
    extern void _TIFFSwab64BitData(TIFF*, tidata_t, tsize_t)
    extern int TIFFFlushData1(TIFF*)
    extern void TIFFFreeDirectory(TIFF*)
    extern int TIFFDefaultDirectory(TIFF*)
    extern void _TIFFSetDefaultCompressionState(TIFF* tif)
    extern int TIFFSetCompressionScheme(TIFF*, int)
    extern int TIFFSetDefaultCompressionState(TIFF*)
    extern uint32 _TIFFDefaultStripSize(TIFF*, uint32)
    extern void _TIFFDefaultTileSize(TIFF*, uint32*, uint32*)

    extern void _TIFFsetByteArray(void**, void*, long)
    extern void _TIFFsetString(char**, char*)
    extern void _TIFFsetShortArray(uint16**, uint16*, long)
    extern void _TIFFsetLongArray(uint32**, uint32*, long)
    extern void _TIFFsetFloatArray(float**, float*, long)
    extern void _TIFFsetDoubleArray(double**, double*, long)

    extern void _TIFFprintAscii(FILE*, const char*)
    extern void _TIFFprintAsciiTag(FILE*, const char*, const char*)

    GLOBALDATA(TIFFErrorHandler,_TIFFwarningHandler)
    GLOBALDATA(TIFFErrorHandler,_TIFFerrorHandler)

    extern int TIFFInitDumpMode(TIFF*, int)
    # #ifdef PACKBITS_SUPPORT
    extern int TIFFInitPackBits(TIFF*, int)
    # #endif
    # #ifdef CCITT_SUPPORT
    extern int TIFFInitCCITTRLE(TIFF*, int), TIFFInitCCITTRLEW(TIFF*, int)
    extern int TIFFInitCCITTFax3(TIFF*, int), TIFFInitCCITTFax4(TIFF*, int)
    # #endif
    # #ifdef THUNDER_SUPPORT
    extern int TIFFInitThunderScan(TIFF*, int)
    # #endif
    # #ifdef NEXT_SUPPORT
    extern int TIFFInitNeXT(TIFF*, int)
    # #endif
    # #ifdef LZW_SUPPORT
    extern int TIFFInitLZW(TIFF*, int)
    # #endif
    # #ifdef OJPEG_SUPPORT
    extern int TIFFInitOJPEG(TIFF*, int)
    # #endif
    # #ifdef JPEG_SUPPORT
    extern int TIFFInitJPEG(TIFF*, int)
    # #endif
    # #ifdef JBIG_SUPPORT
    extern int TIFFInitJBIG(TIFF*, int)
    # #endif
    # #ifdef ZIP_SUPPORT
    extern int TIFFInitZIP(TIFF*, int)
    # #endif
    # #ifdef PIXARLOG_SUPPORT
    extern int TIFFInitPixarLog(TIFF*, int)
    # #endif
    # #ifdef LOGLUV_SUPPORT
    extern int TIFFInitSGILog(TIFF*, int)
    # #endif
    # #ifdef VMS
    _TIFFBuiltinCODECS = [None] * 0  # was TIFFCodec[]
    # #else
    _TIFFBuiltinCODECS = [None] * 0  # was TIFFCodec[]
    # #endif

    # #if defined(__cplusplus)
# #endif
# #endif /* _TIFFIOP_ */
