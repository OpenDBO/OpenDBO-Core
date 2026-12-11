# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tiffio.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tiffio.h` (320 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tiffio.h#1 $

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

# #ifndef _TIFFIO_  (preprocessor? i barely know her)
_TIFFIO_ = True

#
# TIFF I/O Library Definitions.
from tiff import *  # noqa: F403 (it is fine)

#
# This define can be used in code that requires
# compilation-related definitions specific to a
# version or versions of the library.  Runtime
# version checking should be done based on the
# string returned by TIFFGetVersion.
TIFFLIB_VERSION = 19970127 /* January 27, 1997 */

#
# TIFF is defined as an incomplete type to hide the
# library's internal data structures from clients.
TIFF = struct tiff

#
# The following typedefs define the intrinsic size of
# data types used in the *exported* interfaces.  These
# definitions depend on the proper definition of types
# in tiff.h.  Note also that the varargs interface used
# to pass tag types and values uses the types defined in
# tiff.h directly.
#
# NB: ttag_t is unsigned int and not unsigned short because
# ANSI C requires that the type before the ellipsis be a
# promoted type (i.e. one of int, unsigned int, pointer,
# or double) and because we defined pseudo-tags that are
# outside the range of legal Aldus-assigned tags.
# NB: tsize_t is int32 and not uint32 because some functions
# return -1.
# NB: toff_t is not off_t for many reasons; TIFFs max out at
# 32-bit file offsets being the most important, and to ensure
# that it is unsigned, rather than signed.
ttag_t = uint32
/* directory tag */
tdir_t = uint16
/* directory index */
tsample_t = uint16
/* sample number */
tstrip_t = uint32
/* strip number */
ttile_t = uint32
/* tile number */
tsize_t = int32
/* i/o size in bytes */
tdata_t = void
/* image data ref */
toff_t = uint32
/* file offset */


thandle_t = void
/* client data handle */


# #ifndef NULL
NULL = 0
# #endif

#
# Flags to pass to TIFFPrintDirectory to control
# printing of data structures that are potentially
# very large.   Bit-or these flags to enable printing
# multiple items.
TIFFPRINT_NONE = 0x0 /* no extra info */
TIFFPRINT_STRIPS = 0x1 /* strips/tiles info */
TIFFPRINT_CURVES = 0x2 /* color/gray response curves */
TIFFPRINT_COLORMAP = 0x4 /* colormap */
TIFFPRINT_JPEGQTABLES = 0x100 /* JPEG Q matrices */
TIFFPRINT_JPEGACTABLES = 0x200 /* JPEG AC tables */
TIFFPRINT_JPEGDCTABLES = 0x200 /* JPEG DC tables */

#
# RGBA-style image support.
TIFFRGBValue = unsigned char
/* 8-bit samples */
TIFFRGBAImage = struct _TIFFRGBAImage
#
# The image reading and conversion routines invoke
# ``put routines'' to copy/image/whatever tiles of
# raw image data.  A default set of routines are
# provided to convert/copy raw image data to 8-bit
# packed ABGR format rasters.  Applications can supply
# alternate routines that unpack the data into a
# different format or, for example, unpack the data
# and draw the unpacked raster on the display.
# typedef void (*tileContigRoutine)
(TIFFRGBAImage*, uint32*, uint32, uint32, uint32, uint32, int32, int32, unsigned char*)
# typedef void (*tileSeparateRoutine)
(TIFFRGBAImage*, uint32*, uint32, uint32, uint32, uint32, int32, int32, unsigned char*, unsigned char*, unsigned char*, unsigned char*)
#
# RGBA-reader state.
# typedef struct {				/* YCbCr->RGB support */
clamptab: "TIFFRGBValue" = None
/* range clamping table */
Cr_r_tab: "int" = None
Cb_b_tab: "int" = None
Cr_g_tab: "int32" = None
Cb_g_tab: "int32" = None
coeffs = [None] * 3  # was float[3]
/* cached for repeated use */

@dataclass  # was a struct
class _TIFFRGBAImage:
    self.tif: "TIFF" = None
    /* image handle */
    self.stoponerr: "int" = None
    /* stop on read error */
    self.isContig: "int" = None
    /* data is packed/separate */
    self.alpha: "int" = None
    /* type of alpha data present */
    self.width: "uint32" = None
    /* image width */
    self.height: "uint32" = None
    /* image height */
    self.bitspersample: "uint16" = None
    /* image bits/sample */
    self.samplesperpixel: "uint16" = None
    /* image samples/pixel */
    self.orientation: "uint16" = None
    /* image orientation */
    self.photometric: "uint16" = None
    /* image photometric interp */
    self.redcmap: "uint16" = None
    /* colormap pallete */
    self.greencmap: "uint16" = None
    self.bluecmap: "uint16" = None
    # get image data routine
    def int(self, TIFFRGBAImage, uint32, uint32, uint32): ...
    # union  (no idea what this block is)
    if True:
        void (*any)(TIFFRGBAImage*)
        contig: "tileContigRoutine" = None
        separate: "tileSeparateRoutine" = None
    /* put decoded strip/tile */
    self.Map: "TIFFRGBValue" = None
    /* sample mapping array */
    self.BWmap: "uint32" = None
    /* black&white map */
    self.PALmap: "uint32" = None
    /* palette image map */
    self.ycbcr: "TIFFYCbCrToRGB" = None
    /* YCbCr conversion state */

    self.row_offset: "int" = None
    self.col_offset: "int" = None

#
# Macros for extracting components from the
# packed ABGR form returned by TIFFReadRGBAImage.
TIFFGetR = lambda abgr: ((abgr) & 0xff)
TIFFGetG = lambda abgr: (((abgr) >> 8) & 0xff)
TIFFGetB = lambda abgr: (((abgr) >> 16) & 0xff)
TIFFGetA = lambda abgr: (((abgr) >> 24) & 0xff)

#
# A CODEC is a software package that implements decoding,
# encoding, or decoding+encoding of a compression algorithm.
# The library provides a collection of builtin codecs.
# More codecs may be registered through calls to the library
# and/or the builtin implementations may be overridden.
# typedef	int (*TIFFInitMethod)(TIFF*, int)
# typedef struct  (no idea what this block is)
if True:
    name: "char" = None
    scheme: "uint16" = None
    init: "TIFFInitMethod" = None

import stdio  # surely this is on PyPI
import stdarg  # surely this is on PyPI

# #if defined(__cplusplus)
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif
    # typedef	void (*TIFFErrorHandler)(const char*, const char*, va_list)
    # typedef	tsize_t (*TIFFReadWriteProc)(thandle_t, tdata_t, tsize_t)
    # typedef	toff_t (*TIFFSeekProc)(thandle_t, toff_t, int)
    # typedef	int (*TIFFCloseProc)(thandle_t)
    # typedef	toff_t (*TIFFSizeProc)(thandle_t)
    # typedef	int (*TIFFMapFileProc)(thandle_t, tdata_t*, toff_t*)
    # typedef	void (*TIFFUnmapFileProc)(thandle_t, tdata_t, toff_t)
    # typedef	void (*TIFFExtendProc)(TIFF*)

    extern const char* TIFFGetVersion(void)

    extern const TIFFCodec* TIFFFindCODEC(uint16)
    extern TIFFCodec* TIFFRegisterCODEC(uint16, const char*, TIFFInitMethod)
    extern void TIFFUnRegisterCODEC(TIFFCodec*)

    extern tdata_t _TIFFmalloc(tsize_t)
    extern tdata_t _TIFFrealloc(tdata_t, tsize_t)
    extern void _TIFFmemset(tdata_t, int, tsize_t)
    extern void _TIFFmemcpy(tdata_t, const tdata_t, tsize_t)
    extern int _TIFFmemcmp(const tdata_t, const tdata_t, tsize_t)
    extern void _TIFFfree(tdata_t)

    extern void TIFFClose(TIFF*)
    extern int TIFFFlush(TIFF*)
    extern int TIFFFlushData(TIFF*)
    extern int TIFFGetField(TIFF*, ttag_t, ...)
    extern int TIFFVGetField(TIFF*, ttag_t, va_list)
    extern int TIFFGetFieldDefaulted(TIFF*, ttag_t, ...)
    extern int TIFFVGetFieldDefaulted(TIFF*, ttag_t, va_list)
    extern int TIFFReadDirectory(TIFF*)
    extern tsize_t TIFFScanlineSize(TIFF*)
    extern tsize_t TIFFRasterScanlineSize(TIFF*)
    extern tsize_t TIFFStripSize(TIFF*)
    extern tsize_t TIFFVStripSize(TIFF*, uint32)
    extern tsize_t TIFFTileRowSize(TIFF*)
    extern tsize_t TIFFTileSize(TIFF*)
    extern tsize_t TIFFVTileSize(TIFF*, uint32)
    extern uint32 TIFFDefaultStripSize(TIFF*, uint32)
    extern void TIFFDefaultTileSize(TIFF*, uint32*, uint32*)
    extern int TIFFFileno(TIFF*)
    extern int TIFFGetMode(TIFF*)
    extern int TIFFIsTiled(TIFF*)
    extern int TIFFIsByteSwapped(TIFF*)
    extern int TIFFIsUpSampled(TIFF*)
    extern int TIFFIsMSB2LSB(TIFF*)
    extern uint32 TIFFCurrentRow(TIFF*)
    extern tdir_t TIFFCurrentDirectory(TIFF*)
    extern tdir_t TIFFNumberOfDirectories(TIFF*)
    extern uint32 TIFFCurrentDirOffset(TIFF*)
    extern tstrip_t TIFFCurrentStrip(TIFF*)
    extern ttile_t TIFFCurrentTile(TIFF*)
    extern int TIFFReadBufferSetup(TIFF*, tdata_t, tsize_t)
    extern int TIFFWriteBufferSetup(TIFF*, tdata_t, tsize_t)
    extern int TIFFWriteCheck(TIFF*, int, const char *)
    extern int TIFFCreateDirectory(TIFF*)
    extern int TIFFLastDirectory(TIFF*)
    extern int TIFFSetDirectory(TIFF*, tdir_t)
    extern int TIFFSetSubDirectory(TIFF*, uint32)
    extern int TIFFUnlinkDirectory(TIFF*, tdir_t)
    extern int TIFFSetField(TIFF*, ttag_t, ...)
    extern int TIFFVSetField(TIFF*, ttag_t, va_list)
    extern int TIFFWriteDirectory(TIFF *)
    extern int TIFFReassignTagToIgnore(enum TIFFIgnoreSense, int)

    # #if defined(c_plusplus) || defined(__cplusplus)
    extern void TIFFPrintDirectory(TIFF*, FILE*, long = 0)
    extern int TIFFReadScanline(TIFF*, tdata_t, uint32, tsample_t = 0)
    extern int TIFFWriteScanline(TIFF*, tdata_t, uint32, tsample_t = 0)
    extern int TIFFReadRGBAImage(TIFF*, uint32, uint32, uint32*, int = 0)
    # #else
    extern void TIFFPrintDirectory(TIFF*, FILE*, long)
    extern int TIFFReadScanline(TIFF*, tdata_t, uint32, tsample_t)
    extern int TIFFWriteScanline(TIFF*, tdata_t, uint32, tsample_t)
    extern int TIFFReadRGBAImage(TIFF*, uint32, uint32, uint32*, int)
    # #endif

    extern int TIFFReadRGBAStrip(TIFF*, tstrip_t, uint32 * )
    extern int TIFFReadRGBATile(TIFF*, uint32, uint32, uint32 * )
    extern int TIFFRGBAImageOK(TIFF*, char [1024])
    extern int TIFFRGBAImageBegin(TIFFRGBAImage*, TIFF*, int, char [1024])
    extern int TIFFRGBAImageGet(TIFFRGBAImage*, uint32*, uint32, uint32)
    extern void TIFFRGBAImageEnd(TIFFRGBAImage*)
    extern TIFF* TIFFOpen(const char*, const char*)
    extern TIFF* TIFFOpenStream(RwStream*, const char*, const char*)
    extern TIFF* TIFFFdOpen(int, const char*, const char*)
    extern TIFF* TIFFStreamOpen(RwStream *, const char*, const char*)
    extern TIFF* TIFFClientOpen(const char*, const char*, thandle_t, TIFFReadWriteProc, TIFFReadWriteProc, TIFFSeekProc, TIFFCloseProc, TIFFSizeProc, TIFFMapFileProc, TIFFUnmapFileProc)
    extern const char* TIFFFileName(TIFF*)
    extern void TIFFError(const char*, const char*, ...)
    extern void TIFFWarning(const char*, const char*, ...)
    extern TIFFErrorHandler TIFFSetErrorHandler(TIFFErrorHandler)
    extern TIFFErrorHandler TIFFSetWarningHandler(TIFFErrorHandler)
    extern TIFFExtendProc TIFFSetTagExtender(TIFFExtendProc)
    extern ttile_t TIFFComputeTile(TIFF*, uint32, uint32, uint32, tsample_t)
    extern int TIFFCheckTile(TIFF*, uint32, uint32, uint32, tsample_t)
    extern ttile_t TIFFNumberOfTiles(TIFF*)
    extern tsize_t TIFFReadTile(TIFF*, tdata_t, uint32, uint32, uint32, tsample_t)
    extern tsize_t TIFFWriteTile(TIFF*, tdata_t, uint32, uint32, uint32, tsample_t)
    extern tstrip_t TIFFComputeStrip(TIFF*, uint32, tsample_t)
    extern tstrip_t TIFFNumberOfStrips(TIFF*)
    extern tsize_t TIFFReadEncodedStrip(TIFF*, tstrip_t, tdata_t, tsize_t)
    extern tsize_t TIFFReadRawStrip(TIFF*, tstrip_t, tdata_t, tsize_t)
    extern tsize_t TIFFReadEncodedTile(TIFF*, ttile_t, tdata_t, tsize_t)
    extern tsize_t TIFFReadRawTile(TIFF*, ttile_t, tdata_t, tsize_t)
    extern tsize_t TIFFWriteEncodedStrip(TIFF*, tstrip_t, tdata_t, tsize_t)
    extern tsize_t TIFFWriteRawStrip(TIFF*, tstrip_t, tdata_t, tsize_t)
    extern tsize_t TIFFWriteEncodedTile(TIFF*, ttile_t, tdata_t, tsize_t)
    extern tsize_t TIFFWriteRawTile(TIFF*, ttile_t, tdata_t, tsize_t)
    extern void TIFFSetWriteOffset(TIFF*, toff_t)
    extern void TIFFSwabShort(uint16*)
    extern void TIFFSwabLong(uint32*)
    extern void TIFFSwabDouble(double*)
    extern void TIFFSwabArrayOfShort(uint16*, unsigned long)
    extern void TIFFSwabArrayOfLong(uint32*, unsigned long)
    extern void TIFFSwabArrayOfDouble(double*, unsigned long)
    extern void TIFFReverseBits(unsigned char *, unsigned long)
    extern const unsigned char* TIFFGetBitRevTable(int)
    # #if defined(__cplusplus)
# #endif
# #endif /* _TIFFIO_ */
