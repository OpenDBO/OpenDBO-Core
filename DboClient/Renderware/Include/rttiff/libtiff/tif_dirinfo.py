# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_dirinfo.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_dirinfo.c` (409 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_dirinfo.c#1 $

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

#
# TIFF Library.
#
# Core Directory Tag Support.
from tiffiop import *  # noqa: F403 (it is fine)
import stdlib  # surely this is on PyPI

#
# NB: NB: THIS ARRAY IS ASSUMED TO BE SORTED BY TAG.
# If a tag can have both LONG and SHORT types
# then the LONG must be placed before the SHORT for
# writing to work properly.
tiffFieldInfo = [  # initializer list, now a list
    [ TIFFTAG_SUBFILETYPE, 1, 1, TIFF_LONG, FIELD_SUBFILETYPE,
    True, False, "SubfileType" ],
    # XXX SHORT for compatibility w/ old versions of the library
    [ TIFFTAG_SUBFILETYPE, 1, 1, TIFF_SHORT, FIELD_SUBFILETYPE,
    True, False, "SubfileType" ],
    [ TIFFTAG_OSUBFILETYPE, 1, 1, TIFF_SHORT, FIELD_SUBFILETYPE,
    True, False, "OldSubfileType" ],
    [ TIFFTAG_IMAGEWIDTH, 1, 1, TIFF_LONG, FIELD_IMAGEDIMENSIONS,
    False, False, "ImageWidth" ],
    [ TIFFTAG_IMAGEWIDTH, 1, 1, TIFF_SHORT, FIELD_IMAGEDIMENSIONS,
    False, False, "ImageWidth" ],
    [ TIFFTAG_IMAGELENGTH, 1, 1, TIFF_LONG, FIELD_IMAGEDIMENSIONS,
    True, False, "ImageLength" ],
    [ TIFFTAG_IMAGELENGTH, 1, 1, TIFF_SHORT, FIELD_IMAGEDIMENSIONS,
    True, False, "ImageLength" ],
    [ TIFFTAG_BITSPERSAMPLE, -1,-1, TIFF_SHORT, FIELD_BITSPERSAMPLE,
    False, False, "BitsPerSample" ],
    [ TIFFTAG_COMPRESSION, -1, 1, TIFF_SHORT, FIELD_COMPRESSION,
    False, False, "Compression" ],
    [ TIFFTAG_PHOTOMETRIC, 1, 1, TIFF_SHORT, FIELD_PHOTOMETRIC,
    False, False, "PhotometricInterpretation" ],
    [ TIFFTAG_THRESHHOLDING, 1, 1, TIFF_SHORT, FIELD_THRESHHOLDING,
    True, False, "Threshholding" ],
    [ TIFFTAG_CELLWIDTH, 1, 1, TIFF_SHORT, FIELD_IGNORE,
    True, False, "CellWidth" ],
    [ TIFFTAG_CELLLENGTH, 1, 1, TIFF_SHORT, FIELD_IGNORE,
    True, False, "CellLength" ],
    [ TIFFTAG_FILLORDER, 1, 1, TIFF_SHORT, FIELD_FILLORDER,
    False, False, "FillOrder" ],
    [ TIFFTAG_DOCUMENTNAME, -1,-1, TIFF_ASCII, FIELD_DOCUMENTNAME,
    True, False, "DocumentName" ],
    [ TIFFTAG_IMAGEDESCRIPTION, -1,-1, TIFF_ASCII, FIELD_IMAGEDESCRIPTION,
    True, False, "ImageDescription" ],
    [ TIFFTAG_MAKE, -1,-1, TIFF_ASCII, FIELD_MAKE,
    True, False, "Make" ],
    [ TIFFTAG_MODEL, -1,-1, TIFF_ASCII, FIELD_MODEL,
    True, False, "Model" ],
    [ TIFFTAG_STRIPOFFSETS, -1,-1, TIFF_LONG, FIELD_STRIPOFFSETS,
    False, False, "StripOffsets" ],
    [ TIFFTAG_STRIPOFFSETS, -1,-1, TIFF_SHORT, FIELD_STRIPOFFSETS,
    False, False, "StripOffsets" ],
    [ TIFFTAG_ORIENTATION, 1, 1, TIFF_SHORT, FIELD_ORIENTATION,
    False, False, "Orientation" ],
    [ TIFFTAG_SAMPLESPERPIXEL, 1, 1, TIFF_SHORT, FIELD_SAMPLESPERPIXEL,
    False, False, "SamplesPerPixel" ],
    [ TIFFTAG_ROWSPERSTRIP, 1, 1, TIFF_LONG, FIELD_ROWSPERSTRIP,
    False, False, "RowsPerStrip" ],
    [ TIFFTAG_ROWSPERSTRIP, 1, 1, TIFF_SHORT, FIELD_ROWSPERSTRIP,
    False, False, "RowsPerStrip" ],
    [ TIFFTAG_STRIPBYTECOUNTS, -1,-1, TIFF_LONG, FIELD_STRIPBYTECOUNTS,
    False, False, "StripByteCounts" ],
    [ TIFFTAG_STRIPBYTECOUNTS, -1,-1, TIFF_SHORT, FIELD_STRIPBYTECOUNTS,
    False, False, "StripByteCounts" ],
    [ TIFFTAG_MINSAMPLEVALUE, -2,-1, TIFF_SHORT, FIELD_MINSAMPLEVALUE,
    True, False, "MinSampleValue" ],
    [ TIFFTAG_MAXSAMPLEVALUE, -2,-1, TIFF_SHORT, FIELD_MAXSAMPLEVALUE,
    True, False, "MaxSampleValue" ],
    [ TIFFTAG_XRESOLUTION, 1, 1, TIFF_RATIONAL, FIELD_RESOLUTION,
    False, False, "XResolution" ],
    [ TIFFTAG_YRESOLUTION, 1, 1, TIFF_RATIONAL, FIELD_RESOLUTION,
    False, False, "YResolution" ],
    [ TIFFTAG_PLANARCONFIG, 1, 1, TIFF_SHORT, FIELD_PLANARCONFIG,
    False, False, "PlanarConfiguration" ],
    [ TIFFTAG_PAGENAME, -1,-1, TIFF_ASCII, FIELD_PAGENAME,
    True, False, "PageName" ],
    [ TIFFTAG_XPOSITION, 1, 1, TIFF_RATIONAL, FIELD_POSITION,
    True, False, "XPosition" ],
    [ TIFFTAG_YPOSITION, 1, 1, TIFF_RATIONAL, FIELD_POSITION,
    True, False, "YPosition" ],
    [ TIFFTAG_FREEOFFSETS, -1,-1, TIFF_LONG, FIELD_IGNORE,
    False, False, "FreeOffsets" ],
    [ TIFFTAG_FREEBYTECOUNTS, -1,-1, TIFF_LONG, FIELD_IGNORE,
    False, False, "FreeByteCounts" ],
    [ TIFFTAG_GRAYRESPONSEUNIT, 1, 1, TIFF_SHORT, FIELD_IGNORE,
    True, False, "GrayResponseUnit" ],
    [ TIFFTAG_GRAYRESPONSECURVE,-1,-1, TIFF_SHORT, FIELD_IGNORE,
    True, False, "GrayResponseCurve" ],
    [ TIFFTAG_RESOLUTIONUNIT, 1, 1, TIFF_SHORT, FIELD_RESOLUTIONUNIT,
    False, False, "ResolutionUnit" ],
    [ TIFFTAG_PAGENUMBER, 2, 2, TIFF_SHORT, FIELD_PAGENUMBER,
    True, False, "PageNumber" ],
    [ TIFFTAG_COLORRESPONSEUNIT, 1, 1, TIFF_SHORT, FIELD_IGNORE,
    True, False, "ColorResponseUnit" ],
    # #ifdef COLORIMETRY_SUPPORT  (preprocessor? i barely know her)
    [ TIFFTAG_TRANSFERFUNCTION, -1,-1, TIFF_SHORT, FIELD_TRANSFERFUNCTION,
    True, False, "TransferFunction" ],
    # #endif
    [ TIFFTAG_SOFTWARE, -1,-1, TIFF_ASCII, FIELD_SOFTWARE,
    True, False, "Software" ],
    [ TIFFTAG_DATETIME, 20,20, TIFF_ASCII, FIELD_DATETIME,
    True, False, "DateTime" ],
    [ TIFFTAG_ARTIST, -1,-1, TIFF_ASCII, FIELD_ARTIST,
    True, False, "Artist" ],
    [ TIFFTAG_HOSTCOMPUTER, -1,-1, TIFF_ASCII, FIELD_HOSTCOMPUTER,
    True, False, "HostComputer" ],
    # #ifdef COLORIMETRY_SUPPORT
    [ TIFFTAG_WHITEPOINT, 2, 2, TIFF_RATIONAL,FIELD_WHITEPOINT,
    True, False, "WhitePoint" ],
    [ TIFFTAG_PRIMARYCHROMATICITIES,6,6,TIFF_RATIONAL,FIELD_PRIMARYCHROMAS,
    True, False, "PrimaryChromaticities" ],
    # #endif
    [ TIFFTAG_COLORMAP, -1,-1, TIFF_SHORT, FIELD_COLORMAP,
    True, False, "ColorMap" ],
    [ TIFFTAG_HALFTONEHINTS, 2, 2, TIFF_SHORT, FIELD_HALFTONEHINTS,
    True, False, "HalftoneHints" ],
    [ TIFFTAG_TILEWIDTH, 1, 1, TIFF_LONG, FIELD_TILEDIMENSIONS,
    False, False, "TileWidth" ],
    [ TIFFTAG_TILEWIDTH, 1, 1, TIFF_SHORT, FIELD_TILEDIMENSIONS,
    False, False, "TileWidth" ],
    [ TIFFTAG_TILELENGTH, 1, 1, TIFF_LONG, FIELD_TILEDIMENSIONS,
    False, False, "TileLength" ],
    [ TIFFTAG_TILELENGTH, 1, 1, TIFF_SHORT, FIELD_TILEDIMENSIONS,
    False, False, "TileLength" ],
    [ TIFFTAG_TILEOFFSETS, -1, 1, TIFF_LONG, FIELD_STRIPOFFSETS,
    False, False, "TileOffsets" ],
    [ TIFFTAG_TILEBYTECOUNTS, -1, 1, TIFF_LONG, FIELD_STRIPBYTECOUNTS,
    False, False, "TileByteCounts" ],
    [ TIFFTAG_TILEBYTECOUNTS, -1, 1, TIFF_SHORT, FIELD_STRIPBYTECOUNTS,
    False, False, "TileByteCounts" ],
    # #ifdef TIFFTAG_SUBIFD
    [ TIFFTAG_SUBIFD, -1,-1, TIFF_LONG, FIELD_SUBIFD,
    True, True, "SubIFD" ],
    # #endif
    # #ifdef CMYK_SUPPORT		/* 6.0 CMYK tags */
    [ TIFFTAG_INKSET, 1, 1, TIFF_SHORT, FIELD_INKSET,
    False, False, "InkSet" ],
    [ TIFFTAG_INKNAMES, -1,-1, TIFF_ASCII, FIELD_INKNAMES,
    True, True, "InkNames" ],
    [ TIFFTAG_NUMBEROFINKS, 1, 1, TIFF_SHORT, FIELD_NUMBEROFINKS,
    True, False, "NumberOfInks" ],
    [ TIFFTAG_DOTRANGE, 2, 2, TIFF_SHORT, FIELD_DOTRANGE,
    False, False, "DotRange" ],
    [ TIFFTAG_DOTRANGE, 2, 2, TIFF_BYTE, FIELD_DOTRANGE,
    False, False, "DotRange" ],
    [ TIFFTAG_TARGETPRINTER, -1,-1, TIFF_ASCII, FIELD_TARGETPRINTER,
    True, False, "TargetPrinter" ],
    # #endif
    [ TIFFTAG_EXTRASAMPLES, -1,-1, TIFF_SHORT, FIELD_EXTRASAMPLES,
    False, False, "ExtraSamples" ],
    # XXX for bogus Adobe Photoshop v2.5 files
    [ TIFFTAG_EXTRASAMPLES, -1,-1, TIFF_BYTE, FIELD_EXTRASAMPLES,
    False, False, "ExtraSamples" ],
    [ TIFFTAG_SAMPLEFORMAT, -1,-1, TIFF_SHORT, FIELD_SAMPLEFORMAT,
    False, False, "SampleFormat" ],
    [ TIFFTAG_SMINSAMPLEVALUE, -2,-1, TIFF_ANY, FIELD_SMINSAMPLEVALUE,
    True, False, "SMinSampleValue" ],
    [ TIFFTAG_SMAXSAMPLEVALUE, -2,-1, TIFF_ANY, FIELD_SMAXSAMPLEVALUE,
    True, False, "SMaxSampleValue" ],
    # #ifdef YCBCR_SUPPORT		/* 6.0 YCbCr tags */
    [ TIFFTAG_YCBCRCOEFFICIENTS, 3, 3, TIFF_RATIONAL, FIELD_YCBCRCOEFFICIENTS,
    False, False, "YCbCrCoefficients" ],
    [ TIFFTAG_YCBCRSUBSAMPLING, 2, 2, TIFF_SHORT, FIELD_YCBCRSUBSAMPLING,
    False, False, "YCbCrSubsampling" ],
    [ TIFFTAG_YCBCRPOSITIONING, 1, 1, TIFF_SHORT, FIELD_YCBCRPOSITIONING,
    False, False, "YCbCrPositioning" ],
    # #endif
    # #ifdef COLORIMETRY_SUPPORT
    [ TIFFTAG_REFERENCEBLACKWHITE,6,6,TIFF_RATIONAL, FIELD_REFBLACKWHITE,
    True, False, "ReferenceBlackWhite" ],
    # XXX temporarily accept LONG for backwards compatibility
    [ TIFFTAG_REFERENCEBLACKWHITE,6,6,TIFF_LONG, FIELD_REFBLACKWHITE,
    True, False, "ReferenceBlackWhite" ],
    # #endif
    # begin SGI tags
    [ TIFFTAG_MATTEING, 1, 1, TIFF_SHORT, FIELD_EXTRASAMPLES,
    False, False, "Matteing" ],
    [ TIFFTAG_DATATYPE, -2,-1, TIFF_SHORT, FIELD_SAMPLEFORMAT,
    False, False, "DataType" ],
    [ TIFFTAG_IMAGEDEPTH, 1, 1, TIFF_LONG, FIELD_IMAGEDEPTH,
    False, False, "ImageDepth" ],
    [ TIFFTAG_IMAGEDEPTH, 1, 1, TIFF_SHORT, FIELD_IMAGEDEPTH,
    False, False, "ImageDepth" ],
    [ TIFFTAG_TILEDEPTH, 1, 1, TIFF_LONG, FIELD_TILEDEPTH,
    False, False, "TileDepth" ],
    [ TIFFTAG_TILEDEPTH, 1, 1, TIFF_SHORT, FIELD_TILEDEPTH,
    False, False, "TileDepth" ],
    # end SGI tags
    # #ifdef IPTC_SUPPORT
    # #ifdef PHOTOSHOP_SUPPORT
    [ TIFFTAG_RICHTIFFIPTC, -1,-1, TIFF_LONG, FIELD_RICHTIFFIPTC,
    False, True, "RichTIFFIPTC" ],
    # #else
    [ TIFFTAG_RICHTIFFIPTC, -1,-3, TIFF_UNDEFINED, FIELD_RICHTIFFIPTC,
    False, True, "RichTIFFIPTC" ],
    # #endif
    # #endif
    # #ifdef PHOTOSHOP_SUPPORT
    [ TIFFTAG_PHOTOSHOP, -1,-3, TIFF_UNDEFINED, FIELD_PHOTOSHOP,
    False, True, "Photoshop" ],
    [ TIFFTAG_PHOTOSHOP, -1,-1, TIFF_BYTE, FIELD_PHOTOSHOP,
    False, True, "Photoshop" ],
    # #endif
    # #ifdef ICC_SUPPORT
    [ TIFFTAG_ICCPROFILE, -1,-3, TIFF_UNDEFINED, FIELD_ICCPROFILE,
    False, True, "ICC Profile" ],
    # #endif
    [ TIFFTAG_STONITS, 1, 1, TIFF_DOUBLE, FIELD_STONITS,
    False, False, "StoNits" ],
    # begin Pixar tags
    [ TIFFTAG_PIXAR_IMAGEFULLWIDTH, 1, 1, TIFF_LONG, FIELD_IMAGEFULLWIDTH,
    True, False, "ImageFullWidth" ],
    [ TIFFTAG_PIXAR_IMAGEFULLLENGTH, 1, 1, TIFF_LONG, FIELD_IMAGEFULLLENGTH,
    True, False, "ImageFullLength" ],
    [ TIFFTAG_PIXAR_TEXTUREFORMAT, -1,-1, TIFF_ASCII, FIELD_TEXTUREFORMAT,
    True, False, "TextureFormat" ],
    [ TIFFTAG_PIXAR_WRAPMODES, -1,-1, TIFF_ASCII, FIELD_WRAPMODES,
    True, False, "TextureWrapModes" ],
    [ TIFFTAG_PIXAR_FOVCOT, 1, 1, TIFF_FLOAT, FIELD_FOVCOT,
    True, False, "FieldOfViewCotan" ],
    [ TIFFTAG_PIXAR_MATRIX_WORLDTOSCREEN, 16,16, TIFF_FLOAT,
    FIELD_MATRIX_WORLDTOSCREEN, True, False, "MatrixWorldToScreen" ],
    [ TIFFTAG_PIXAR_MATRIX_WORLDTOCAMERA, 16,16, TIFF_FLOAT,
    FIELD_MATRIX_WORLDTOCAMERA, True, False, "MatrixWorldToCamera" ],
    # end Pixar tags
    ]
N = lambda a: (len(a) / len(a[0]))

void
_TIFFSetupFieldInfo(TIFF* tif)
    if tif.tif_fieldinfo:
        _TIFFfree(tif.tif_fieldinfo)
        tif.tif_nfields = 0
    _TIFFMergeFieldInfo(tif, tiffFieldInfo, N(tiffFieldInfo))

int: "static" = None
tagCompare(const void* a, const void* b)
    ta = *a
    tb = *b
    # NB: be careful of return values for 16-bit platforms
    if ta.field_tag != tb.field_tag:
        return (ta.field_tag < tb.field_tag ? -1 : 1)
    else:
        return (tb.field_type < ta.field_type ? -1 : 1)

void
_TIFFMergeFieldInfo(TIFF* tif, const TIFFFieldInfo info[], int n)
    tp: "TIFFFieldInfo" = None
    i: "int" = None

    if tif.tif_nfields > 0:
        tif.tif_fieldinfo = (TIFFFieldInfo**)
        _TIFFrealloc(tif.tif_fieldinfo, (tif.tif_nfields+n) * len(TIFFFieldInfo*))
    else:
        tif.tif_fieldinfo = (TIFFFieldInfo**)
        _TIFFmalloc(n * len(TIFFFieldInfo*))
    tp = tif.tif_fieldinfo[tif.tif_nfields]
    for i in range(0, n):
        tp[i] = (TIFFFieldInfo*) info[i]; /* XXX */
    #
    # NB: the core tags are presumed sorted correctly.
    if tif.tif_nfields > 0:
        qsort(tif.tif_fieldinfo, (tif.tif_nfields += n), len(TIFFFieldInfo*), tagCompare)
    else:
        tif.tif_nfields += n

void
_TIFFPrintFieldInfo(TIFF* tif, FILE* fd)
    i: "int" = None

    fprintf(fd, "%s: \n", tif.tif_name)
    for i in range(0, tif.tif_nfields):
        fip = tif.tif_fieldinfo[i]
        fprintf(fd, "field[%2d] %5lu, %2d, %2d, %d, %2d, %5s, %5s, %s\n" , i , fip.field_tag , fip.field_readcount, fip.field_writecount , fip.field_type , fip.field_bit , fip.field_oktochange ? "TRUE" : "FALSE" , fip.field_passcount ? "TRUE" : "FALSE" , fip.field_name )

tiffDataWidth = [  # initializer list, now a list
    1, /* nothing */,
    1, /* TIFF_BYTE */,
    1, /* TIFF_ASCII */,
    2, /* TIFF_SHORT */,
    4, /* TIFF_LONG */,
    8, /* TIFF_RATIONAL */,
    1, /* TIFF_SBYTE */,
    1, /* TIFF_UNDEFINED */,
    2, /* TIFF_SSHORT */,
    4, /* TIFF_SLONG */,
    8, /* TIFF_SRATIONAL */,
    4, /* TIFF_FLOAT */,
    8, /* TIFF_DOUBLE */,
    ]

#
# Return nearest TIFFDataType to the sample type of an image.
TIFFDataType
_TIFFSampleToTagType(TIFF* tif)
    bps = TIFFhowmany(tif.tif_dir.td_bitspersample, 8)

    match tif.tif_dir.td_sampleformat:
        case SAMPLEFORMAT_IEEEFP:
            return (bps == 4 ? TIFF_FLOAT : TIFF_DOUBLE)
        case SAMPLEFORMAT_INT:
            return (bps <= 1 ? TIFF_SBYTE : bps <= 2 ? TIFF_SSHORT : TIFF_SLONG)
        case SAMPLEFORMAT_UINT:
            return (bps <= 1 ? TIFF_BYTE : bps <= 2 ? TIFF_SHORT : TIFF_LONG)
        case SAMPLEFORMAT_VOID:
            return (TIFF_UNDEFINED)
    # NOTREACHED
    return (TIFF_UNDEFINED)

const TIFFFieldInfo*
_TIFFFindFieldInfo(TIFF* tif, ttag_t tag, TIFFDataType dt)
    last = None
    int i, n

    if last and last.field_tag == tag and (dt == TIFF_ANY or dt == last.field_type):
        return (last)
    # NB: if table gets big, use sorted search (e.g. binary search)
    for i in range(0, n = tif.tif_nfields, n):
        fip = tif.tif_fieldinfo[i]
        if fip.field_tag == tag and (dt == TIFF_ANY or fip.field_type == dt):
            return (last = fip)
    return ((const TIFFFieldInfo *)0)

import stdio  # surely this is on PyPI

const TIFFFieldInfo*
_TIFFFieldWithTag(TIFF* tif, ttag_t tag)


    fip = _TIFFFindFieldInfo(tif, tag, TIFF_ANY)

    RWFUNCTION(RWSTRING("_TIFFFieldWithTag"))

    if not fip:
        TIFFError("TIFFFieldWithTag", "Internal error, unknown tag 0x%x", tag)
        RWASSERT(fip != None)
        # NOTREACHED


    RWRETURN(fip)
