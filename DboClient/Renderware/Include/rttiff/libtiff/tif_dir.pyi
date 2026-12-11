# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_dir.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_dir.h` (269 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_dir.h#1 $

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

# #ifndef _TIFFDIR_  (preprocessor? i barely know her)
_TIFFDIR_ = True
#
# ``Library-private'' Directory-related Definitions.

#
# Internal format of a TIFF directory entry.
# typedef	struct  (no idea what this block is)
if True:
    FIELD_SETLONGS = 3
    # bit vector of fields that are set
    td_fieldsset = [None] * FIELD_SETLONGS  # was u_long[FIELD_SETLONGS]

    uint32 td_imagewidth, td_imagelength, td_imagedepth
    uint32 td_tilewidth, td_tilelength, td_tiledepth
    td_subfiletype: "uint32" = None
    td_bitspersample: "uint16" = None
    td_sampleformat: "uint16" = None
    td_compression: "uint16" = None
    td_photometric: "uint16" = None
    td_threshholding: "uint16" = None
    td_fillorder: "uint16" = None
    td_orientation: "uint16" = None
    td_samplesperpixel: "uint16" = None
    td_rowsperstrip: "uint32" = None
    uint16 td_minsamplevalue, td_maxsamplevalue
    double td_sminsamplevalue, td_smaxsamplevalue
    float td_xresolution, td_yresolution
    td_resolutionunit: "uint16" = None
    td_planarconfig: "uint16" = None
    float td_xposition, td_yposition
    td_pagenumber = [None] * 2  # was uint16[2]
    td_colormap = [None] * 3  # was uint16[3]
    td_halftonehints = [None] * 2  # was uint16[2]
    td_extrasamples: "uint16" = None
    td_sampleinfo: "uint16" = None
    td_stonits: "double" = None
    td_documentname: "char" = None
    td_artist: "char" = None
    td_datetime: "char" = None
    td_hostcomputer: "char" = None
    td_imagedescription: "char" = None
    td_make: "char" = None
    td_model: "char" = None
    td_software: "char" = None
    td_pagename: "char" = None
    td_stripsperimage: "tstrip_t" = None
    td_nstrips: "tstrip_t" = None
    /* size of offset & bytecount arrays */
    td_stripoffset: "uint32" = None
    td_stripbytecount: "uint32" = None
    # #if SUBIFD_SUPPORT
    td_nsubifd: "uint16" = None
    td_subifd: "uint32" = None
    # #endif
    # #ifdef YCBCR_SUPPORT
    td_ycbcrcoeffs: "float" = None
    td_ycbcrsubsampling = [None] * 2  # was uint16[2]
    td_ycbcrpositioning: "uint16" = None
    # #endif
    # #ifdef COLORIMETRY_SUPPORT
    td_whitepoint: "float" = None
    td_primarychromas: "float" = None
    td_refblackwhite: "float" = None
    td_transferfunction = [None] * 3  # was uint16[3]
    # #endif
    # #ifdef CMYK_SUPPORT
    td_inkset: "uint16" = None
    td_ninks: "uint16" = None
    td_dotrange = [None] * 2  # was uint16[2]
    td_inknameslen: "int" = None
    td_inknames: "char" = None
    td_targetprinter: "char" = None
    # #endif
    # #ifdef ICC_SUPPORT
    td_profileLength: "uint32" = None
    td_profileData: "void" = None
    # #endif
    # #ifdef PHOTOSHOP_SUPPORT
    td_photoshopLength: "uint32" = None
    td_photoshopData: "void" = None
    # #endif
    # #ifdef IPTC_SUPPORT
    td_richtiffiptcLength: "uint32" = None
    td_richtiffiptcData: "void" = None
    # #endif
    # Begin Pixar Tag values.
    uint32 td_imagefullwidth, td_imagefulllength
    td_textureformat: "char" = None
    td_wrapmodes: "char" = None
    td_fovcot: "float" = None
    td_matrixWorldToScreen: "float" = None
    td_matrixWorldToCamera: "float" = None
    # End Pixar Tag Values.

#
# Field flags used to indicate fields that have
# been set in a directory, and to reference fields
# when manipulating a directory.

#
# FIELD_IGNORE is used to signify tags that are to
# be processed but otherwise ignored.  This permits
# antiquated tags to be quietly read and discarded.
# Note that a bit *is* allocated for ignored tags;
# this is understood by the directory reading logic
# which uses this fact to avoid special-case handling
FIELD_IGNORE = 0

# multi-item fields
FIELD_IMAGEDIMENSIONS = 1
FIELD_TILEDIMENSIONS = 2
FIELD_RESOLUTION = 3
FIELD_POSITION = 4

# single-item fields
FIELD_SUBFILETYPE = 5
FIELD_BITSPERSAMPLE = 6
FIELD_COMPRESSION = 7
FIELD_PHOTOMETRIC = 8
FIELD_THRESHHOLDING = 9
FIELD_FILLORDER = 10
FIELD_DOCUMENTNAME = 11
FIELD_IMAGEDESCRIPTION = 12
FIELD_MAKE = 13
FIELD_MODEL = 14
FIELD_ORIENTATION = 15
FIELD_SAMPLESPERPIXEL = 16
FIELD_ROWSPERSTRIP = 17
FIELD_MINSAMPLEVALUE = 18
FIELD_MAXSAMPLEVALUE = 19
FIELD_PLANARCONFIG = 20
FIELD_PAGENAME = 21
FIELD_RESOLUTIONUNIT = 22
FIELD_PAGENUMBER = 23
FIELD_STRIPBYTECOUNTS = 24
FIELD_STRIPOFFSETS = 25
FIELD_COLORMAP = 26
FIELD_ARTIST = 27
FIELD_DATETIME = 28
FIELD_HOSTCOMPUTER = 29
FIELD_SOFTWARE = 30
FIELD_EXTRASAMPLES = 31
FIELD_SAMPLEFORMAT = 32
FIELD_SMINSAMPLEVALUE = 33
FIELD_SMAXSAMPLEVALUE = 34
FIELD_IMAGEDEPTH = 35
FIELD_TILEDEPTH = 36
FIELD_HALFTONEHINTS = 37
FIELD_YCBCRCOEFFICIENTS = 38
FIELD_YCBCRSUBSAMPLING = 39
FIELD_YCBCRPOSITIONING = 40
FIELD_REFBLACKWHITE = 41
FIELD_WHITEPOINT = 42
FIELD_PRIMARYCHROMAS = 43
FIELD_TRANSFERFUNCTION = 44
FIELD_INKSET = 45
FIELD_INKNAMES = 46
FIELD_DOTRANGE = 47
FIELD_TARGETPRINTER = 48
FIELD_SUBIFD = 49
FIELD_NUMBEROFINKS = 50
FIELD_ICCPROFILE = 51
FIELD_PHOTOSHOP = 52
FIELD_RICHTIFFIPTC = 53
FIELD_STONITS = 54
# Begin PIXAR
FIELD_IMAGEFULLWIDTH = 55
FIELD_IMAGEFULLLENGTH = 56
FIELD_TEXTUREFORMAT = 57
FIELD_WRAPMODES = 58
FIELD_FOVCOT = 59
FIELD_MATRIX_WORLDTOSCREEN = 60
FIELD_MATRIX_WORLDTOCAMERA = 61
# end of support for well-known tags; codec-private tags follow
FIELD_CODEC = 62 /* base of codec-private tags */
#
# Pseudo-tags don't normally need field bits since they
# are not written to an output file (by definition).
# The library also has express logic to always query a
# codec for a pseudo-tag so allocating a field bit for
# one is a waste.   If codec wants to promote the notion
# of a pseudo-tag being ``set'' or ``unset'' then it can
# do using internal state flags without polluting the
# field bit space defined for real tags.
FIELD_PSEUDO = 0

FIELD_LAST = (32*FIELD_SETLONGS-1)

TIFFExtractData = lambda tif, type, v: None
(((tif).tif_header.tiff_magic == TIFF_BIGENDIAN ? \ ((v) >> (tif).tif_typeshift[type]) & (tif).tif_typemask[type] : \ (v) & (tif).tif_typemask[type]))
TIFFInsertData = lambda tif, type, v: None
(((tif).tif_header.tiff_magic == TIFF_BIGENDIAN ? \ ((v) & (tif).tif_typemask[type]) << (tif).tif_typeshift[type] : \ (v) & (tif).tif_typemask[type]))

# typedef	struct  (no idea what this block is)
if True:
    field_tag: "ttag_t" = None
    /* field's tag */
    field_readcount: "short" = None
    /* read count/TIFF_VARIABLE/TIFF_SPP */
    field_writecount: "short" = None
    /* write count/TIFF_VARIABLE */
    field_type: "TIFFDataType" = None
    /* type of associated data */
    field_bit: "u_short" = None
    /* bit in fieldsset bit vector */
    field_oktochange: "u_char" = None
    /* if True, can change while writing */
    field_passcount: "u_char" = None
    /* if True, pass dir count on set */
    field_name: "char" = None
    /* ASCII name */

TIFF_ANY = TIFF_NOTYPE /* for field descriptor searching */
TIFF_VARIABLE = -1 /* marker for variable length tags */
TIFF_SPP = -2 /* marker for SamplesPerPixel tags */
TIFF_VARIABLE2 = -3 /* marker for uint32 var-length tags */

tiffDataWidth = [None] * 0  # was int[]
/* table of tag datatype widths */

BITn = lambda n: (((u_long)1)<<((n)&0x1f))
BITFIELDn = lambda tif, n: ((tif).tif_dir.td_fieldsset[(n)/32])
TIFFFieldSet = lambda tif, field: (BITFIELDn(tif, field) & BITn(field))
TIFFSetFieldBit = lambda tif, field: (BITFIELDn(tif, field) |= BITn(field))
TIFFClrFieldBit = lambda tif, field: (BITFIELDn(tif, field) &= ~BITn(field))

FieldSet = lambda fields, f: (fields[(f)/32] & BITn(f))
ResetFieldBit = lambda fields, f: (fields[(f)/32] &= ~BITn(f))

# #if defined(__cplusplus)
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif
    extern void _TIFFSetupFieldInfo(TIFF*)
    extern void _TIFFMergeFieldInfo(TIFF*, const TIFFFieldInfo[], int)
    extern void _TIFFPrintFieldInfo(TIFF*, FILE*)
    extern const TIFFFieldInfo* _TIFFFindFieldInfo(TIFF*, ttag_t, TIFFDataType)
    extern const TIFFFieldInfo* _TIFFFieldWithTag(TIFF*, ttag_t)
    extern TIFFDataType _TIFFSampleToTagType(TIFF*)
    # #if defined(__cplusplus)
# #endif
# #endif /* _TIFFDIR_ */
