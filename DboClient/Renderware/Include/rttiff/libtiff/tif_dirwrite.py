# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_dirwrite.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_dirwrite.c` (1048 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_dirwrite.c#1 $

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
# Directory Write Support Routines.
from tiffiop import *  # noqa: F403 (it is fine)

# #if HAVE_IEEEFP  (preprocessor? i barely know her)
TIFFCvtNativeToIEEEFloat = lambda tif, n, fp: None
TIFFCvtNativeToIEEEDouble = lambda tif, n, dp: None
# #else
def TIFFCvtNativeToIEEEFloat(arg0, uint32, float) -> None: ...
def TIFFCvtNativeToIEEEDouble(arg0, uint32, double) -> None: ...
# #endif

def TIFFWriteNormalTag(arg0, arg1, TIFFFieldInfo) -> "int": ...
def TIFFSetupShortLong(arg0, ttag_t, arg2, uint32) -> None: ...
def TIFFSetupShortPair(arg0, ttag_t, arg2) -> "int": ...
def TIFFWritePerSampleShorts(arg0, ttag_t, arg2) -> "int": ...
def TIFFWritePerSampleAnys(arg0, arg1, ttag_t, arg3) -> "int": ...
def TIFFWriteShortTable(arg0, ttag_t, arg2, uint32, uint16) -> "int": ...
def TIFFWriteShortArray(arg0, arg1, ttag_t, arg3, uint32, uint16) -> "int": ...
def TIFFWriteLongArray(arg0, arg1, ttag_t, arg3, uint32, uint32) -> "int": ...
def TIFFWriteRationalArray(arg0, arg1, ttag_t, arg3, uint32, float) -> "int": ...
def TIFFWriteFloatArray(arg0, arg1, ttag_t, arg3, uint32, float) -> "int": ...
def TIFFWriteDoubleArray(arg0, arg1, ttag_t, arg3, uint32, double) -> "int": ...
def TIFFWriteByteArray(arg0, arg1, char) -> "int": ...
def TIFFWriteAnyArray(arg0, arg1, ttag_t, arg3, uint32, double) -> "int": ...
# #ifdef COLORIMETRY_SUPPORT
def TIFFWriteTransferFunction(arg0, arg1) -> "int": ...
# #endif
# #ifdef CMYK_SUPPORT
def TIFFWriteInkNames(arg0, arg1) -> "int": ...
# #endif
def TIFFWriteData(arg0, arg1, char) -> "int": ...
def TIFFLinkDirectory(arg0) -> "int": ...

WriteRationalPair = lambda type, tag1, v1, tag2, v2: {
if not TIFFWriteRational(tif, type, tag1, dir, v1):
    \
raise GotoError('bad')  # python does not do goto. we are sorry.
\
if not TIFFWriteRational(tif, type, tag2, dir+1, v2):
    \
raise GotoError('bad')  # python does not do goto. we are sorry.
\
dir += 1
\
TIFFWriteRational = lambda tif, type, tag, dir, v: None
def TIFFWriteRationalArray(tif, type, tag, dir, v):
    # #ifndef TIFFWriteRational
    def TIFFWriteRational(arg0, arg1, ttag_t, arg3, float) -> "int": ...
# #endif

#
# Write the contents of the current directory
# to the specified file.  This routine doesn't
# handle overwriting a directory with auxiliary
# storage that's been changed.
int
def TIFFWriteDirectory(tif):
    dircount: "uint16" = None
    diroff: "toff_t" = None
    tag: "ttag_t" = None
    nfields: "uint32" = None
    dirsize: "tsize_t" = None
    data: "char" = None
    dir: "TIFFDirEntry" = None
    td: "TIFFDirectory" = None
    u_long b, fields[FIELD_SETLONGS]
    int fi, nfi

    if tif.tif_mode == O_RDONLY:
        return (1)
    #
    # Clear write state so that subsequent images with
    # different characteristics get the right buffers
    # setup for them.
    if tif.tif_flags & TIFF_POSTENCODE:
        tif.tif_flags &= ~TIFF_POSTENCODE
        if not (*tif.tif_postencode)(tif):
            TIFFError(tif.tif_name, "Error post-encoding before directory write")
            return (0)
    (*tif.tif_close)(tif); /* shutdown encoder */
    #
    # Flush any data that might have been written
    # by the compression close+cleanup routines.
    if tif.tif_rawcc > 0 and not TIFFFlushData1(tif):
        TIFFError(tif.tif_name, "Error flushing data before directory write")
        return (0)
    if (tif.tif_flags & TIFF_MYBUFFER) and tif.tif_rawdata:
        _TIFFfree(tif.tif_rawdata)
        tif.tif_rawdata = None
        tif.tif_rawcc = 0
        tif.tif_rawdatasize = 0
    tif.tif_flags &= ~(TIFF_BEENWRITING|TIFF_BUFFERSETUP)

    td = tif.tif_dir
    #
    # Size the directory so that we can calculate
    # offsets for the data items that aren't kept
    # in-place in each field.
    nfields = 0
    for b in range(0, FIELD_LAST + 1):
        if TIFFFieldSet(tif, b):
            nfields += (b < FIELD_SUBFILETYPE ? 2 : 1)
    dirsize = nfields * len(TIFFDirEntry)
    data = _TIFFmalloc(dirsize)
    if data == None:
        TIFFError(tif.tif_name, "Cannot write directory, out of space")
        return (0)
    #
    # Directory hasn't been placed yet, put
    # it at the end of the file and link it
    # into the existing directory structure.
    if tif.tif_diroff == 0 and not TIFFLinkDirectory(tif):
        raise GotoError('bad')  # python does not do goto. we are sorry.
    tif.tif_dataoff = ( tif.tif_diroff + len(uint16) + dirsize + len(toff_t))
    if tif.tif_dataoff & 1:
        tif.tif_dataoff += 1
    TIFFSeekFile(tif, tif.tif_dataoff, SEEK_SET)
    tif.tif_curdir += 1
    dir = data
    #
    # Setup external form of directory
    # entries and write data items.
    _TIFFmemcpy(fields, td.td_fieldsset, len(fields))
    #
    # Write out ExtraSamples tag only if
    # extra samples are present in the data.
    if FieldSet(fields, FIELD_EXTRASAMPLES) and not td.td_extrasamples:
        ResetFieldBit(fields, FIELD_EXTRASAMPLES)
        nfields -= 1
        dirsize -= len(TIFFDirEntry)
    /*XXX*/
    while True:  # was: for(fi = 0, nfi = tif->tif_nfields; nfi > 0; nfi--, fi++)  TODO(snake): figure out what this loop does
        fip = tif.tif_fieldinfo[fi]
        if not FieldSet(fields, fip.field_bit):
            continue
        match fip.field_bit:
            case FIELD_STRIPOFFSETS:
                #
                # We use one field bit for both strip and tile
                # offsets, and so must be careful in selecting
                # the appropriate field descriptor (so that tags
                # are written in sorted order).
                tag = isTiled(tif) ?
            TIFFTAG_TILEOFFSETS : TIFFTAG_STRIPOFFSETS
            if tag != fip.field_tag:
                continue
            if not TIFFWriteLongArray(tif, TIFF_LONG, tag, dir, td.td_nstrips, td.td_stripoffset):
                raise GotoError('bad')  # python does not do goto. we are sorry.
            break
            case FIELD_STRIPBYTECOUNTS:
                #
                # We use one field bit for both strip and tile
                # byte counts, and so must be careful in selecting
                # the appropriate field descriptor (so that tags
                # are written in sorted order).
                tag = isTiled(tif) ?
            TIFFTAG_TILEBYTECOUNTS : TIFFTAG_STRIPBYTECOUNTS
            if tag != fip.field_tag:
                continue
            if not TIFFWriteLongArray(tif, TIFF_LONG, tag, dir, td.td_nstrips, td.td_stripbytecount):
                raise GotoError('bad')  # python does not do goto. we are sorry.
            break
            case FIELD_ROWSPERSTRIP:
                TIFFSetupShortLong(tif, TIFFTAG_ROWSPERSTRIP, dir, td.td_rowsperstrip)
            break
            case FIELD_COLORMAP:
                if not TIFFWriteShortTable(tif, TIFFTAG_COLORMAP, dir, 3, td.td_colormap):
                    raise GotoError('bad')  # python does not do goto. we are sorry.
            break
            case FIELD_IMAGEDIMENSIONS:
                TIFFSetupShortLong(tif, TIFFTAG_IMAGEWIDTH, dir += 1, td.td_imagewidth)
            TIFFSetupShortLong(tif, TIFFTAG_IMAGELENGTH, dir, td.td_imagelength)
            break
            case FIELD_TILEDIMENSIONS:
                TIFFSetupShortLong(tif, TIFFTAG_TILEWIDTH, dir += 1, td.td_tilewidth)
            TIFFSetupShortLong(tif, TIFFTAG_TILELENGTH, dir, td.td_tilelength)
            break
            case FIELD_POSITION:
                WriteRationalPair(TIFF_RATIONAL, TIFFTAG_XPOSITION, td.td_xposition, TIFFTAG_YPOSITION, td.td_yposition)
            break
            case FIELD_RESOLUTION:
                WriteRationalPair(TIFF_RATIONAL, TIFFTAG_XRESOLUTION, td.td_xresolution, TIFFTAG_YRESOLUTION, td.td_yresolution)
            break
            case FIELD_BITSPERSAMPLE:
                case FIELD_MINSAMPLEVALUE:
                    case FIELD_MAXSAMPLEVALUE:
                        case FIELD_SAMPLEFORMAT:
                            if not TIFFWritePerSampleShorts(tif, fip.field_tag, dir):
                                raise GotoError('bad')  # python does not do goto. we are sorry.
            break
            case FIELD_SMINSAMPLEVALUE:
                case FIELD_SMAXSAMPLEVALUE:
                    if not TIFFWritePerSampleAnys(tif, _TIFFSampleToTagType(tif), fip.field_tag, dir):
                        raise GotoError('bad')  # python does not do goto. we are sorry.
            break
            case FIELD_PAGENUMBER:
                case FIELD_HALFTONEHINTS:
                    # #ifdef YCBCR_SUPPORT
                    case FIELD_YCBCRSUBSAMPLING:
                        # #endif
                        # #ifdef CMYK_SUPPORT
                        case FIELD_DOTRANGE:
                            # #endif
                            if not TIFFSetupShortPair(tif, fip.field_tag, dir):
                                raise GotoError('bad')  # python does not do goto. we are sorry.
            break
            # #ifdef CMYK_SUPPORT
            case FIELD_INKNAMES:
                if not TIFFWriteInkNames(tif, dir):
                    raise GotoError('bad')  # python does not do goto. we are sorry.
            break
            # #endif
            # #ifdef COLORIMETRY_SUPPORT
            case FIELD_TRANSFERFUNCTION:
                if not TIFFWriteTransferFunction(tif, dir):
                    raise GotoError('bad')  # python does not do goto. we are sorry.
            break
            # #endif
            # #if SUBIFD_SUPPORT
            case FIELD_SUBIFD:
                if not TIFFWriteNormalTag(tif, dir, fip):
                    raise GotoError('bad')  # python does not do goto. we are sorry.
            #
            # Total hack: if this directory includes a SubIFD
            # tag then force the next <n> directories to be
            # written as ``sub directories'' of this one.  This
            # is used to write things like thumbnails and
            # image masks that one wants to keep out of the
            # normal directory linkage access mechanism.
            if dir.tdir_count > 0:
                tif.tif_flags |= TIFF_INSUBIFD
                tif.tif_nsubifd = dir.tdir_count
                if dir.tdir_count > 1:
                    tif.tif_subifdoff = dir.tdir_offset
                else:
                    tif.tif_subifdoff = ( tif.tif_diroff + len(uint16) + ((char*)&dir.tdir_offset-data))
            break
            # #endif
            case _:
                if not TIFFWriteNormalTag(tif, dir, fip):
                    raise GotoError('bad')  # python does not do goto. we are sorry.
            break
        dir += 1
        ResetFieldBit(fields, fip.field_bit)
    #
    # Write directory.
    dircount = nfields
    diroff = tif.tif_nextdiroff
    if tif.tif_flags & TIFF_SWAB:
        #
        # The file's byte order is opposite to the
        # native machine architecture.  We overwrite
        # the directory information with impunity
        # because it'll be released below after we
        # write it to the file.  Note that all the
        # other tag construction routines assume that
        # we do this byte-swapping; i.e. they only
        # byte-swap indirect data.
        while True:  # was: for(dir = (TIFFDirEntry*) data; dircount; dir++, dircount--)  TODO(snake): figure out what this loop does
            TIFFSwabArrayOfShort(dir.tdir_tag, 2)
            TIFFSwabArrayOfLong(dir.tdir_count, 2)
        dircount = nfields
        TIFFSwabShort(dircount)
        TIFFSwabLong(diroff)
    TIFFSeekFile(tif, tif.tif_diroff, SEEK_SET)
    if not WriteOK(tif, dircount, len(dircount)):
        TIFFError(tif.tif_name, "Error writing directory count")
        raise GotoError('bad')  # python does not do goto. we are sorry.
    if not WriteOK(tif, data, dirsize):
        TIFFError(tif.tif_name, "Error writing directory contents")
        raise GotoError('bad')  # python does not do goto. we are sorry.
    if not WriteOK(tif, diroff, len(diroff)):
        TIFFError(tif.tif_name, "Error writing directory link")
        raise GotoError('bad')  # python does not do goto. we are sorry.
    TIFFFreeDirectory(tif)
    _TIFFfree(data)
    tif.tif_flags &= ~TIFF_DIRTYDIRECT
    (*tif.tif_cleanup)(tif)

    #
    # Reset directory-related state for subsequent
    # directories.
    TIFFCreateDirectory(tif)
    return (1)
    bad:
        pass  # TODO(snake): port the rest of this
    _TIFFfree(data)
    return (0)
# #undef WriteRationalPair

#
# Process tags that are not special cased.
int: "static" = None
def TIFFWriteNormalTag(tif, dir, fip):
    wc = fip.field_writecount
    wc2: "uint32" = None

    dir.tdir_tag = fip.field_tag
    dir.tdir_type = fip.field_type
    dir.tdir_count = wc
    WRITEF = lambda x,y: x(tif, fip.field_type, fip.field_tag, dir, wc, y)
    match fip.field_type:
        case TIFF_SHORT:
            case TIFF_SSHORT:
                if wc > 1:
                    wp: "uint16" = None
                    if wc == TIFF_VARIABLE:
                        TIFFGetField(tif, fip.field_tag, wc, wp)
                    else:
                        TIFFGetField(tif, fip.field_tag, wp)
                    if not WRITEF(TIFFWriteShortArray, wp):
                        return (0)
        else:
            sv: "uint16" = None
            TIFFGetField(tif, fip.field_tag, sv)
            dir.tdir_offset =
            TIFFInsertData(tif, dir.tdir_type, sv)
        break
        case TIFF_LONG:
            case TIFF_SLONG:
                if wc > 1:
                    lp: "uint32" = None
                    if wc == TIFF_VARIABLE:
                        TIFFGetField(tif, fip.field_tag, wc, lp)
                    else:
                        TIFFGetField(tif, fip.field_tag, lp)
                    if not WRITEF(TIFFWriteLongArray, lp):
                        return (0)
        else:
            # XXX handle LONG->SHORT conversion
            TIFFGetField(tif, fip.field_tag, dir.tdir_offset)
        break
        case TIFF_RATIONAL:
            case TIFF_SRATIONAL:
                if wc > 1:
                    fp: "float" = None
                    if wc == TIFF_VARIABLE:
                        TIFFGetField(tif, fip.field_tag, wc, fp)
                    else:
                        TIFFGetField(tif, fip.field_tag, fp)
                    if not WRITEF(TIFFWriteRationalArray, fp):
                        return (0)
        else:
            fv: "float" = None
            TIFFGetField(tif, fip.field_tag, fv)
            if not WRITEF(TIFFWriteRationalArray, fv):
                return (0)
        break
        case TIFF_FLOAT:
            if wc > 1:
                fp: "float" = None
                if wc == TIFF_VARIABLE:
                    TIFFGetField(tif, fip.field_tag, wc, fp)
                else:
                    TIFFGetField(tif, fip.field_tag, fp)
                if not WRITEF(TIFFWriteFloatArray, fp):
                    return (0)
        else:
            fv: "float" = None
            TIFFGetField(tif, fip.field_tag, fv)
            if not WRITEF(TIFFWriteFloatArray, fv):
                return (0)
        break
        case TIFF_DOUBLE:
            if wc > 1:
                dp: "double" = None
                if wc == TIFF_VARIABLE:
                    TIFFGetField(tif, fip.field_tag, wc, dp)
                else:
                    TIFFGetField(tif, fip.field_tag, dp)
                if not WRITEF(TIFFWriteDoubleArray, dp):
                    return (0)
        else:
            dv: "double" = None
            TIFFGetField(tif, fip.field_tag, dv)
            if not WRITEF(TIFFWriteDoubleArray, dv):
                return (0)
        break
        case TIFF_ASCII:
            { char* cp
        TIFFGetField(tif, fip.field_tag, cp)
        dir.tdir_count = (strlen(cp) + 1)
        if not TIFFWriteByteArray(tif, dir, cp):
            return (0)
    break

    # added based on patch request from MARTIN.MCBRIDE.MM@agfa.co.uk,
    # correctness not verified (FW, 99/08)
    case TIFF_BYTE:
        case TIFF_SBYTE:
            if wc > 1:
                cp: "char" = None
                if wc == TIFF_VARIABLE:
                    TIFFGetField(tif, fip.field_tag, wc, cp)
                    dir.tdir_count = wc
                else:
                    TIFFGetField(tif, fip.field_tag, cp)
                if not TIFFWriteByteArray(tif, dir, cp):
                    return (0)
    else:
        cv: "char" = None
        TIFFGetField(tif, fip.field_tag, cv)
        if not TIFFWriteByteArray(tif, dir, cv):
            return (0)
    break

    case TIFF_UNDEFINED:
        { char* cp
    if wc == TIFF_VARIABLE:
        TIFFGetField(tif, fip.field_tag, wc, cp)
        dir.tdir_count = wc
    elif wc == TIFF_VARIABLE2:
        TIFFGetField(tif, fip.field_tag, wc2, cp)
        dir.tdir_count = wc2
    else:
        TIFFGetField(tif, fip.field_tag, cp)
    if not TIFFWriteByteArray(tif, dir, cp):
        return (0)
break

case TIFF_NOTYPE:
    break
return (1)
# #undef WRITEF

#
# Setup a directory entry with either a SHORT
# or LONG type according to the value.
void: "static" = None
def TIFFSetupShortLong(tif, tag, dir, v):
    dir.tdir_tag = tag
    dir.tdir_count = 1
    if v > 0xffff:
        dir.tdir_type = TIFF_LONG
        dir.tdir_offset = v
    else:
        dir.tdir_type = TIFF_SHORT
        dir.tdir_offset = TIFFInsertData(tif, TIFF_SHORT, v)
# #undef MakeShortDirent

# #ifndef TIFFWriteRational
#
# Setup a RATIONAL directory entry and
# write the associated indirect value.
int: "static" = None
def TIFFWriteRational(tif, type, tag, dir, v):
    return (TIFFWriteRationalArray(tif, type, tag, dir, 1, v))
# #endif

NITEMS = lambda x: (len(x) / len(x[0]))
#
# Setup a directory entry that references a
# samples/pixel array of SHORT values and
# (potentially) write the associated indirect
# values.
int: "static" = None
def TIFFWritePerSampleShorts(tif, tag, dir):
    uint16 buf[10], v
    w = buf
    int i, status, samples = tif.tif_dir.td_samplesperpixel

    if samples > NITEMS(buf):
        w = _TIFFmalloc(samples * len(uint16))
    TIFFGetField(tif, tag, v)
    for i in range(0, samples):
        w[i] = v
    status = TIFFWriteShortArray(tif, TIFF_SHORT, tag, dir, samples, w)
    if w != buf:
        _TIFFfree(w)
    return (status)

#
# Setup a directory entry that references a samples/pixel array of ``type''
# values and (potentially) write the associated indirect values.  The source
# data from TIFFGetField() for the specified tag must be returned as double.
int: "static" = None
def TIFFWritePerSampleAnys(tif, type, tag, dir):
    double buf[10], v
    w = buf
    int i, status
    samples = tif.tif_dir.td_samplesperpixel

    if samples > NITEMS(buf):
        w = _TIFFmalloc(samples * len(double))
    TIFFGetField(tif, tag, v)
    for i in range(0, samples):
        w[i] = v
    status = TIFFWriteAnyArray(tif, type, tag, dir, samples, w)
    if w != buf:
        _TIFFfree(w)
    return (status)
# #undef NITEMS

#
# Setup a pair of shorts that are returned by
# value, rather than as a reference to an array.
int: "static" = None
def TIFFSetupShortPair(tif, tag, dir):
    v = [None] * 2  # was uint16[2]

    TIFFGetField(tif, tag, v[0], v[1])
    return (TIFFWriteShortArray(tif, TIFF_SHORT, tag, dir, 2, v))

#
# Setup a directory entry for an NxM table of shorts,
# where M is known to be 2**bitspersample, and write
# the associated indirect data.
int: "static" = None
def TIFFWriteShortTable(tif, tag, dir, n, table):
    uint32 i, off

    dir.tdir_tag = tag
    dir.tdir_type = TIFF_SHORT
    # XXX -- yech, fool TIFFWriteData
    dir.tdir_count = (1<<tif.tif_dir.td_bitspersample)
    off = tif.tif_dataoff
    for i in range(0, n):
        if not TIFFWriteData(tif, dir, table[i]):
            return (0)
    dir.tdir_count *= n
    dir.tdir_offset = off
    return (1)

#
# Write/copy data associated with an ASCII or opaque tag value.
int: "static" = None
def TIFFWriteByteArray(tif, dir, cp):
    if dir.tdir_count > 4:
        if not TIFFWriteData(tif, dir, cp):
            return (0)
    else:
        _TIFFmemcpy(dir.tdir_offset, cp, dir.tdir_count)
    return (1)

#
# Setup a directory entry of an array of SHORT
# or SSHORT and write the associated indirect values.
int: "static" = None
def TIFFWriteShortArray(tif, type, tag, dir, n, v):
    dir.tdir_tag = tag
    dir.tdir_type = type
    dir.tdir_count = n
    if n <= 2:
        if tif.tif_header.tiff_magic == TIFF_BIGENDIAN:
            dir.tdir_offset = (v[0] << 16)
            if n == 2:
                dir.tdir_offset |= v[1] & 0xffff
        else:
            dir.tdir_offset = v[0] & 0xffff
            if n == 2:
                dir.tdir_offset |= v[1] << 16
        return (1)
    else:
        return (TIFFWriteData(tif, dir, v))

#
# Setup a directory entry of an array of LONG
# or SLONG and write the associated indirect values.
int: "static" = None
def TIFFWriteLongArray(tif, type, tag, dir, n, v):
    dir.tdir_tag = tag
    dir.tdir_type = type
    dir.tdir_count = n
    if n == 1:
        dir.tdir_offset = v[0]
        return (1)
    else:
        return (TIFFWriteData(tif, dir, v))

#
# Setup a directory entry of an array of RATIONAL
# or SRATIONAL and write the associated indirect values.
int: "static" = None
def TIFFWriteRationalArray(tif, type, tag, dir, n, v):
    i: "uint32" = None
    t: "uint32" = None
    status: "int" = None

    dir.tdir_tag = tag
    dir.tdir_type = type
    dir.tdir_count = n
    t = _TIFFmalloc(2*n * len(uint32))
    for i in range(0, n):
        fv = v[i]
        sign = 1
        den: "uint32" = None

        if fv < 0:
            if type == TIFF_RATIONAL:
                TIFFWarning(tif.tif_name, "\"%s\": Information lost writing value (%g) as (unsigned) RATIONAL", _TIFFFieldWithTag(tif,tag).field_name, fv)
                fv = 0
            else:
                fv = -fv, sign = -1
        den = 1
        if fv > 0:
            while fv < 1<<(31-3) and den < 1<<(31-3):
                fv *= 1<<3, den *= 1<<3
        t[2*i+0] = (uint32)
        IntFromFloatMacro((sign * (fv + 0.5)))
        t[2*i+1] = den
    status = TIFFWriteData(tif, dir, t)
    _TIFFfree(t)
    return (status)

int: "static" = None
def TIFFWriteFloatArray(tif, type, tag, dir, n, v):
    dir.tdir_tag = tag
    dir.tdir_type = type
    dir.tdir_count = n
    TIFFCvtNativeToIEEEFloat(tif, n, v)
    if n == 1:
        dir.tdir_offset = *(uint32*) v[0]
        return (1)
    else:
        return (TIFFWriteData(tif, dir, v))

int: "static" = None
def TIFFWriteDoubleArray(tif, type, tag, dir, n, v):
    dir.tdir_tag = tag
    dir.tdir_type = type
    dir.tdir_count = n
    TIFFCvtNativeToIEEEDouble(tif, n, v)
    return (TIFFWriteData(tif, dir, v))

#
# Write an array of ``type'' values for a specified tag (i.e. this is a tag
# which is allowed to have different types, e.g. SMaxSampleType).
# Internally the data values are represented as double since a double can
# hold any of the TIFF tag types (yes, this should really be an abstract
# type tany_t for portability).  The data is converted into the specified
# type in a temporary buffer and then handed off to the appropriate array
# writer.
int: "static" = None
def TIFFWriteAnyArray(tif, type, tag, dir, n, v):
    buf = [None] * 10 * len(double)  # was char[10 * sizeof(double)]
    w = buf
    int i, status = 0

    if n * tiffDataWidth[type] > sizeof buf:
        w = _TIFFmalloc(n * tiffDataWidth[type])
    match type:
        case TIFF_BYTE:
            { uint8* bp = w
        for i in range(0, n):

            bp[i] = (uint8)
            IntFromFloatMacro(v[i])

        dir.tdir_tag = tag
        dir.tdir_type = type
        dir.tdir_count = n
        if not TIFFWriteByteArray(tif, dir, bp):
            raise GotoError('out')  # python does not do goto. we are sorry.
    break
    case TIFF_SBYTE:
        { int8* bp = w
    for i in range(0, n):
        bp[i] = (int8)
        IntFromFloatMacro(v[i])

    dir.tdir_tag = tag
    dir.tdir_type = type
    dir.tdir_count = n
    if not TIFFWriteByteArray(tif, dir, bp):
        raise GotoError('out')  # python does not do goto. we are sorry.
break
case TIFF_SHORT:
    { uint16* bp = w
for i in range(0, n):
    bp[i] = (uint16)
    IntFromFloatMacro((v[i]))

if not TIFFWriteShortArray(tif, type, tag, dir, n, bp):
    raise GotoError('out')  # python does not do goto. we are sorry.
break
case TIFF_SSHORT:
    { int16* bp = w
for i in range(0, n):
    bp[i] = (int16)
    IntFromFloatMacro((v[i]))

if not TIFFWriteShortArray(tif, type, tag, dir, n, bp):
    raise GotoError('out')  # python does not do goto. we are sorry.
break
case TIFF_LONG:
    { uint32* bp = w
for i in range(0, n):
    bp[i] = (uint32)
    IntFromFloatMacro((v[i]))

if not TIFFWriteLongArray(tif, type, tag, dir, n, bp):
    raise GotoError('out')  # python does not do goto. we are sorry.
break
case TIFF_SLONG:
    { int32* bp = w
for i in range(0, n):
    bp[i] = (int32)
    IntFromFloatMacro((v[i]))

if not TIFFWriteLongArray(tif, type, tag, dir, n, bp):
    raise GotoError('out')  # python does not do goto. we are sorry.
break
case TIFF_FLOAT:
    { float* bp = w
for i in range(0, n):
    bp[i] = v[i]
if not TIFFWriteFloatArray(tif, type, tag, dir, n, bp):
    raise GotoError('out')  # python does not do goto. we are sorry.
break
case TIFF_DOUBLE:
    return (TIFFWriteDoubleArray(tif, type, tag, dir, n, v))
case _:
    # TIFF_NOTYPE
    # TIFF_ASCII
    # TIFF_UNDEFINED
    # TIFF_RATIONAL
    # TIFF_SRATIONAL
    raise GotoError('out')  # python does not do goto. we are sorry.
status = 1
out:
    pass  # TODO(snake): port the rest of this
if w != buf:
    _TIFFfree(w)
return (status)

# #ifdef COLORIMETRY_SUPPORT
int: "static" = None
def TIFFWriteTransferFunction(tif, dir):
    td = &tif.tif_dir
    n = (1<<td.td_bitspersample) * len(uint16)
    tf = td.td_transferfunction
    ncols: "int" = None

    #
    # Check if the table can be written as a single column,
    # or if it must be written as 3 columns.  Note that we
    # write a 3-column tag if there are 2 samples/pixel and
    # a single column of data won't suffice--hmm.
    match td.td_samplesperpixel - td.td_extrasamples:
        case _:
            if (_TIFFmemcmp(tf[0], tf[2], n))
        case 2:
            if (_TIFFmemcmp(tf[0], tf[1], n))
        case 1:
            case 0: ncols = 1
    return (TIFFWriteShortTable(tif, TIFFTAG_TRANSFERFUNCTION, dir, ncols, tf))
# #endif

# #ifdef CMYK_SUPPORT
int: "static" = None
def TIFFWriteInkNames(tif, dir):
    td = &tif.tif_dir

    dir.tdir_tag = TIFFTAG_INKNAMES
    dir.tdir_type = TIFF_ASCII
    dir.tdir_count = td.td_inknameslen
    return (TIFFWriteByteArray(tif, dir, td.td_inknames))
# #endif

#
# Write a contiguous directory item.
int: "static" = None
def TIFFWriteData(tif, dir, cp):
    cc: "tsize_t" = None

    if tif.tif_flags & TIFF_SWAB:
        match dir.tdir_type:
            case TIFF_SHORT:
                case TIFF_SSHORT:
                    TIFFSwabArrayOfShort(cp, dir.tdir_count)
            break
            case TIFF_LONG:
                case TIFF_SLONG:
                    case TIFF_FLOAT:
                        TIFFSwabArrayOfLong(cp, dir.tdir_count)
            break
            case TIFF_RATIONAL:
                case TIFF_SRATIONAL:
                    TIFFSwabArrayOfLong(cp, 2*dir.tdir_count)
            break
            case TIFF_DOUBLE:
                TIFFSwabArrayOfDouble(cp, dir.tdir_count)
            break
    dir.tdir_offset = tif.tif_dataoff
    cc = dir.tdir_count * tiffDataWidth[dir.tdir_type]
    if SeekOK(tif, dir.tdir_offset) and WriteOK(tif, cp, cc):
        tif.tif_dataoff += (cc + 1) & ~1
        return (1)
    TIFFError(tif.tif_name, "Error writing data for field \"%s\"", _TIFFFieldWithTag(tif, dir.tdir_tag).field_name)
    return (0)

#
# Link the current directory into the
# directory chain for the file.
int: "static" = None
def TIFFLinkDirectory(tif):
    module = "TIFFLinkDirectory"
    nextdir: "toff_t" = None
    toff_t diroff, off

    tif.tif_diroff = (TIFFSeekFile(tif, (toff_t) 0, SEEK_END)+1) &~ 1
    diroff = tif.tif_diroff
    if tif.tif_flags & TIFF_SWAB:
        TIFFSwabLong(diroff)
    # #if SUBIFD_SUPPORT
    if tif.tif_flags & TIFF_INSUBIFD:
        TIFFSeekFile(tif, tif.tif_subifdoff, SEEK_SET)
        if not WriteOK(tif, diroff, len(diroff)):
            TIFFError(module, "%s: Error writing SubIFD directory link", tif.tif_name)
            return (0)
        #
        # Advance to the next SubIFD or, if this is
        # the last one configured, revert back to the
        # normal directory linkage.
        if tif -= 1.tif_nsubifd:
            tif.tif_subifdoff += len(diroff)
        else:
            tif.tif_flags &= ~TIFF_INSUBIFD
        return (1)
    # #endif
    if tif.tif_header.tiff_diroff == 0:
        #
        # First directory, overwrite offset in header.
        tif.tif_header.tiff_diroff = tif.tif_diroff
        HDROFF = lambda f: ((toff_t) &(((TIFFHeader*) 0).f))
        TIFFSeekFile(tif, HDROFF(tiff_diroff), SEEK_SET)
        if not WriteOK(tif, diroff, len(diroff)):
            TIFFError(tif.tif_name, "Error writing TIFF header")
            return (0)
        return (1)
    #
    # Not the first directory, search to the last and append.
    nextdir = tif.tif_header.tiff_diroff
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        dircount: "uint16" = None

        if not SeekOK(tif, nextdir) or not ReadOK(tif, dircount, len(dircount)):
            TIFFError(module, "Error fetching directory count")
            return (0)
        if tif.tif_flags & TIFF_SWAB:
            TIFFSwabShort(dircount)
        TIFFSeekFile(tif, dircount * len(TIFFDirEntry), SEEK_CUR)
        if not ReadOK(tif, nextdir, len(nextdir)):
            TIFFError(module, "Error fetching directory link")
            return (0)
        if tif.tif_flags & TIFF_SWAB:
            TIFFSwabLong(nextdir)
    if not (nextdir != 0): break  # end of do-while
    off = TIFFSeekFile(tif, 0, SEEK_CUR); /* get current offset */
    TIFFSeekFile(tif, off - len(nextdir), SEEK_SET)
    if not WriteOK(tif, diroff, len(diroff)):
        TIFFError(module, "Error writing directory link")
        return (0)
    return (1)
