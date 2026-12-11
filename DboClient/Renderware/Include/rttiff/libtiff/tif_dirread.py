# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_dirread.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_dirread.c` (1384 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_dirread.c#1 $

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
# Directory Read Support Routines.
from tiffiop import *  # noqa: F403 (it is fine)

IGNORE = 0 /* tag placeholder used below */

# #if HAVE_IEEEFP  (preprocessor? i barely know her)
TIFFCvtIEEEFloatToNative = lambda tif, n, fp: None
TIFFCvtIEEEDoubleToNative = lambda tif, n, dp: None
# #else
def TIFFCvtIEEEFloatToNative(arg0, uint32, float) -> None: ...
def TIFFCvtIEEEDoubleToNative(arg0, uint32, double) -> None: ...
# #endif

def EstimateStripByteCounts(arg0, arg1, uint16) -> None: ...
def MissingRequired(arg0, char) -> None: ...
def CheckDirCount(arg0, arg1, uint32) -> "int": ...
def TIFFFetchData(arg0, arg1, char) -> "tsize_t": ...
def TIFFFetchString(arg0, arg1, char) -> "tsize_t": ...
def TIFFFetchRational(arg0, arg1) -> "float": ...
def TIFFFetchNormalTag(arg0, arg1) -> "int": ...
def TIFFFetchPerSampleShorts(arg0, arg1, int) -> "int": ...
def TIFFFetchPerSampleAnys(arg0, arg1, double) -> "int": ...
def TIFFFetchShortArray(arg0, arg1, uint16) -> "int": ...
def TIFFFetchStripThing(arg0, arg1, long, uint32) -> "int": ...
def TIFFFetchExtraSamples(arg0, arg1) -> "int": ...
def TIFFFetchRefBlackWhite(arg0, arg1) -> "int": ...
def TIFFFetchFloat(arg0, arg1) -> "float": ...
def TIFFFetchFloatArray(arg0, arg1, float) -> "int": ...
def TIFFFetchDoubleArray(arg0, arg1, double) -> "int": ...
def TIFFFetchAnyArray(arg0, arg1, double) -> "int": ...
def TIFFFetchShortPair(arg0, arg1) -> "int": ...
def ChopUpSingleUncompressedStrip(arg0) -> None: ...

static char *
def CheckMalloc(tif, n, what):
    cp = _TIFFmalloc(n)
    if cp == None:
        TIFFError(tif.tif_name, "No space %s", what)
    return (cp)

#
# Read the next TIFF directory from a file
# and convert it to the internal format.
# We read directories sequentially.
int
def TIFFReadDirectory(tif):
    register TIFFDirEntry* dp
    register int n
    register TIFFDirectory* td
    dir: "TIFFDirEntry" = None
    iv: "int" = None
    v: "long" = None
    dv: "double" = None
    fip: "TIFFFieldInfo" = None
    fix: "int" = None
    dircount: "uint16" = None
    nextdiroff: "toff_t" = None
    cp: "char" = None
    diroutoforderwarning = 0

    tif.tif_diroff = tif.tif_nextdiroff
    if tif.tif_diroff == 0:
        /* no more directories */
    return (0)
    #
    # Cleanup any previous compression state.
    (*tif.tif_cleanup)(tif)
    tif.tif_curdir += 1
    nextdiroff = 0
    if not isMapped(tif):
        if not SeekOK(tif, tif.tif_diroff):
            TIFFError(tif.tif_name, "Seek error accessing TIFF directory")
            return (0)
        if not ReadOK(tif, dircount, len(uint16)):
            TIFFError(tif.tif_name, "Can not read TIFF directory count")
            return (0)
        if tif.tif_flags & TIFF_SWAB:
            TIFFSwabShort(dircount)
        dir = CheckMalloc(tif, dircount * len(TIFFDirEntry), "to read TIFF directory")
        if dir == None:
            return (0)
        if not ReadOK(tif, dir, dircount*len(TIFFDirEntry)):
            TIFFError(tif.tif_name, "Can not read TIFF directory")
            raise GotoError('bad')  # python does not do goto. we are sorry.
        #
        # Read offset to next directory for sequential scans.
        if not ReadOK(tif, nextdiroff, len(uint32)):
            raise GotoError('bad')  # python does not do goto. we are sorry.
    else:
        off = tif.tif_diroff

        if off + len(uint16) > tif.tif_size:
            TIFFError(tif.tif_name, "Can not read TIFF directory count")
            return (0)
        else:
            _TIFFmemcpy(dircount, tif.tif_base + off, len(uint16))
        off += len(uint16)
        if tif.tif_flags & TIFF_SWAB:
            TIFFSwabShort(dircount)
        dir = CheckMalloc(tif, dircount * len(TIFFDirEntry), "to read TIFF directory")
        if dir == None:
            return (0)
        if off + dircount*len(TIFFDirEntry) > tif.tif_size:
            TIFFError(tif.tif_name, "Can not read TIFF directory")
            raise GotoError('bad')  # python does not do goto. we are sorry.
        else:
            _TIFFmemcpy(dir, tif.tif_base + off, dircount*len(TIFFDirEntry))
        off += dircount* len(TIFFDirEntry)
        if off + len(uint32) <= tif.tif_size:
            _TIFFmemcpy(nextdiroff, tif.tif_base+off, len(uint32))
    if tif.tif_flags & TIFF_SWAB:
        TIFFSwabLong(nextdiroff)
    tif.tif_nextdiroff = nextdiroff

    tif.tif_flags &= ~TIFF_BEENWRITING
    /* reset before dir */
    #
    # Setup default value and then make a pass over
    # the fields to check type and tag information,
    # and to extract info required to size data
    # structures.  A second pass is made afterwards
    # to read in everthing not taken in the first pass.
    td = tif.tif_dir
    # free any old stuff and reinit
    TIFFFreeDirectory(tif)
    TIFFDefaultDirectory(tif)
    #
    # Electronic Arts writes gray-scale TIFF files
    # without a PlanarConfiguration directory entry.
    # Thus we setup a default value here, even though
    # the TIFF spec says there is no default value.
    TIFFSetField(tif, TIFFTAG_PLANARCONFIG, PLANARCONFIG_CONTIG)

    #
    # Sigh, we must make a separate pass through the
    # directory for the following reason:
    #
    # We must process the Compression tag in the first pass
    # in order to merge in codec-private tag definitions (otherwise
    # we may get complaints about unknown tags).  However, the
    # Compression tag may be dependent on the SamplesPerPixel
    # tag value because older TIFF specs permited Compression
    # to be written as a SamplesPerPixel-count tag entry.
    # Thus if we don't first figure out the correct SamplesPerPixel
    # tag value then we may end up ignoring the Compression tag
    # value because it has an incorrect count value (if the
    # true value of SamplesPerPixel is not 1).
    #
    # It sure would have been nice if Aldus had really thought
    # this stuff through carefully.
    while True:  # was: for(dp = dir, n = dircount; n > 0; n--, dp++)  TODO(snake): figure out what this loop does
        if tif.tif_flags & TIFF_SWAB:
            TIFFSwabArrayOfShort(dp.tdir_tag, 2)
            TIFFSwabArrayOfLong(dp.tdir_count, 2)
        if dp.tdir_tag == TIFFTAG_SAMPLESPERPIXEL:
            if not TIFFFetchNormalTag(tif, dp):
                raise GotoError('bad')  # python does not do goto. we are sorry.
            dp.tdir_tag = IGNORE
    #
    # First real pass over the directory.
    fix = 0
    while True:  # was: for(dp = dir, n = dircount; n > 0; n--, dp++)  TODO(snake): figure out what this loop does

        #
        # Find the field information entry for this tag.
        # Added check for tags to ignore ... [BFC]
        if TIFFReassignTagToIgnore(TIS_EXTRACT, dp.tdir_tag):
            dp.tdir_tag = IGNORE

        if dp.tdir_tag == IGNORE:
            continue

        #
        # Silicon Beach (at least) writes unordered
        # directory tags (violating the spec).  Handle
        # it here, but be obnoxious (maybe they'll fix it?).
        if dp.tdir_tag < tif.tif_fieldinfo[fix].field_tag:
            if not diroutoforderwarning:
                TIFFWarning(tif.tif_name, "invalid TIFF directory; tags are not sorted in ascending order")
                diroutoforderwarning = 1
            fix = 0; /* O(n^2) */
        while fix < tif.tif_nfields and tif.tif_fieldinfo[fix].field_tag < dp.tdir_tag:
            fix += 1
        if fix == tif.tif_nfields or tif.tif_fieldinfo[fix].field_tag != dp.tdir_tag:
            TIFFWarning(tif.tif_name, "unknown field with tag %d (0x%x) ignored", dp.tdir_tag, dp.tdir_tag)
            dp.tdir_tag = IGNORE
            fix = 0
            /* restart search */
            continue
        #
        # Null out old tags that we ignore.
        if tif.tif_fieldinfo[fix].field_bit == FIELD_IGNORE:
            ignore:
                pass  # TODO(snake): port the rest of this
            dp.tdir_tag = IGNORE
            continue
        #
        # Check data type.
        fip = tif.tif_fieldinfo[fix]
        while dp.tdir_type != fip.field_type:
            if fip.field_type == TIFF_ANY:
                /* wildcard */
            break
            fip += 1, fix += 1
            if fix == tif.tif_nfields or fip.field_tag != dp.tdir_tag:
                TIFFWarning(tif.tif_name, "wrong data type %d for \"%s\"; tag ignored", dp.tdir_type, fip[-1].field_name)
                raise GotoError('ignore')  # python does not do goto. we are sorry.
        #
        # Check count if known in advance.
        if fip.field_readcount != TIFF_VARIABLE:
            expected = (fip.field_readcount == TIFF_SPP) ?
            td.td_samplesperpixel :
                pass  # TODO(snake): port the rest of this
            fip.field_readcount
            if not CheckDirCount(tif, dp, expected):
                raise GotoError('ignore')  # python does not do goto. we are sorry.

        match dp.tdir_tag:
            case TIFFTAG_COMPRESSION:
                #
                # The 5.0 spec says the Compression tag has
                # one value, while earlier specs say it has
                # one value per sample.  Because of this, we
                # accept the tag if one value is supplied.
                if dp.tdir_count == 1:
                    v = TIFFExtractData(tif, dp.tdir_type, dp.tdir_offset)
                    if not TIFFSetField(tif, dp.tdir_tag, v):
                        raise GotoError('bad')  # python does not do goto. we are sorry.
                    break
            if not TIFFFetchPerSampleShorts(tif, dp, iv) or not TIFFSetField(tif, dp.tdir_tag, iv):
                raise GotoError('bad')  # python does not do goto. we are sorry.
            dp.tdir_tag = IGNORE
            break
            case TIFFTAG_STRIPOFFSETS:
                case TIFFTAG_STRIPBYTECOUNTS:
                    case TIFFTAG_TILEOFFSETS:
                        case TIFFTAG_TILEBYTECOUNTS:
                            TIFFSetFieldBit(tif, fip.field_bit)
            break
            case TIFFTAG_IMAGEWIDTH:
                case TIFFTAG_IMAGELENGTH:
                    case TIFFTAG_IMAGEDEPTH:
                        case TIFFTAG_TILELENGTH:
                            case TIFFTAG_TILEWIDTH:
                                case TIFFTAG_TILEDEPTH:
                                    case TIFFTAG_PLANARCONFIG:
                                        case TIFFTAG_ROWSPERSTRIP:
                                            if not TIFFFetchNormalTag(tif, dp):
                                                raise GotoError('bad')  # python does not do goto. we are sorry.
            dp.tdir_tag = IGNORE
            break
            case TIFFTAG_EXTRASAMPLES:
                TIFFFetchExtraSamples(tif, dp)
            dp.tdir_tag = IGNORE
            break

    #
    # Allocate directory structure and setup defaults.
    if not TIFFFieldSet(tif, FIELD_IMAGEDIMENSIONS):
        MissingRequired(tif, "ImageLength")
        raise GotoError('bad')  # python does not do goto. we are sorry.
    if not TIFFFieldSet(tif, FIELD_PLANARCONFIG):
        MissingRequired(tif, "PlanarConfiguration")
        raise GotoError('bad')  # python does not do goto. we are sorry.
    #
    # Setup appropriate structures (by strip or by tile)
    if not TIFFFieldSet(tif, FIELD_TILEDIMENSIONS):
        td.td_nstrips = TIFFNumberOfStrips(tif)
        td.td_tilewidth = td.td_imagewidth
        td.td_tilelength = td.td_rowsperstrip
        td.td_tiledepth = td.td_imagedepth
        tif.tif_flags &= ~TIFF_ISTILED
    else:
        td.td_nstrips = TIFFNumberOfTiles(tif)
        tif.tif_flags |= TIFF_ISTILED
    td.td_stripsperimage = td.td_nstrips
    if td.td_planarconfig == PLANARCONFIG_SEPARATE:
        td.td_stripsperimage /= td.td_samplesperpixel
    if not TIFFFieldSet(tif, FIELD_STRIPOFFSETS):
        MissingRequired(tif, isTiled(tif) ? "TileOffsets" : "StripOffsets")
        raise GotoError('bad')  # python does not do goto. we are sorry.

    #
    # Second pass: extract other information.
    while True:  # was: for(dp = dir, n = dircount; n > 0; n--, dp++)  TODO(snake): figure out what this loop does
        if dp.tdir_tag == IGNORE:
            continue
        match dp.tdir_tag:
            case TIFFTAG_MINSAMPLEVALUE:
                case TIFFTAG_MAXSAMPLEVALUE:
                    case TIFFTAG_BITSPERSAMPLE:
                        #
                        # The 5.0 spec says the Compression tag has
                        # one value, while earlier specs say it has
                        # one value per sample.  Because of this, we
                        # accept the tag if one value is supplied.
                        #
                        # The MinSampleValue, MaxSampleValue and
                        # BitsPerSample tags are supposed to be written
                        # as one value/sample, but some vendors incorrectly
                        # write one value only -- so we accept that
                        # as well (yech).
                        if dp.tdir_count == 1:
                            v = TIFFExtractData(tif, dp.tdir_type, dp.tdir_offset)
                            if not TIFFSetField(tif, dp.tdir_tag, v):
                                raise GotoError('bad')  # python does not do goto. we are sorry.
                            break
            # fall thru...
            case TIFFTAG_DATATYPE:
                case TIFFTAG_SAMPLEFORMAT:
                    if not TIFFFetchPerSampleShorts(tif, dp, iv) or not TIFFSetField(tif, dp.tdir_tag, iv):
                        raise GotoError('bad')  # python does not do goto. we are sorry.
            break
            case TIFFTAG_SMINSAMPLEVALUE:
                case TIFFTAG_SMAXSAMPLEVALUE:
                    if not TIFFFetchPerSampleAnys(tif, dp, dv) or not TIFFSetField(tif, dp.tdir_tag, dv):
                        raise GotoError('bad')  # python does not do goto. we are sorry.
            break
            case TIFFTAG_STRIPOFFSETS:
                case TIFFTAG_TILEOFFSETS:
                    if not TIFFFetchStripThing(tif, dp, td.td_nstrips, td.td_stripoffset):
                        raise GotoError('bad')  # python does not do goto. we are sorry.
            break
            case TIFFTAG_STRIPBYTECOUNTS:
                case TIFFTAG_TILEBYTECOUNTS:
                    if not TIFFFetchStripThing(tif, dp, td.td_nstrips, td.td_stripbytecount):
                        raise GotoError('bad')  # python does not do goto. we are sorry.
            break
            case TIFFTAG_COLORMAP:
                case TIFFTAG_TRANSFERFUNCTION:
                    #
                    # TransferFunction can have either 1x or 3x data
                    # values; Colormap can have only 3x items.
                    v = 1<<td.td_bitspersample
            if dp.tdir_tag == TIFFTAG_COLORMAP or dp.tdir_count != v:
                if not CheckDirCount(tif, dp, (3*v)):
                    break
            v *= len(uint16)
            cp = CheckMalloc(tif, dp.tdir_count * len(uint16), "to read \"TransferFunction\" tag")
            if cp != None:
                if TIFFFetchData(tif, dp, cp):
                    #
                    # This deals with there being only
                    # one array to apply to all samples.
                    uint32 c =
                    (uint32)1 << td.td_bitspersample
                    if dp.tdir_count == c:
                        v = 0
                    TIFFSetField(tif, dp.tdir_tag, cp, cp+v, cp+2*v)
                _TIFFfree(cp)
            break
            case TIFFTAG_PAGENUMBER:
                case TIFFTAG_HALFTONEHINTS:
                    case TIFFTAG_YCBCRSUBSAMPLING:
                        case TIFFTAG_DOTRANGE:
                            TIFFFetchShortPair(tif, dp)
            break
            # #ifdef COLORIMETRY_SUPPORT
            case TIFFTAG_REFERENCEBLACKWHITE:
                TIFFFetchRefBlackWhite(tif, dp)
            break
            # #endif
            # BEGIN REV 4.0 COMPATIBILITY
            case TIFFTAG_OSUBFILETYPE:
                v = 0
            match TIFFExtractData(tif, dp.tdir_type, dp.tdir_offset):
                case OFILETYPE_REDUCEDIMAGE:
                    v = FILETYPE_REDUCEDIMAGE
                break
                case OFILETYPE_PAGE:
                    v = FILETYPE_PAGE
                break
            if v:
                TIFFSetField(tif, TIFFTAG_SUBFILETYPE, v)
            break
            # END REV 4.0 COMPATIBILITY
            case _:
                TIFFFetchNormalTag(tif, dp)
            break
    #
    # Verify Palette image has a Colormap.
    if td.td_photometric == PHOTOMETRIC_PALETTE and not TIFFFieldSet(tif, FIELD_COLORMAP):
        MissingRequired(tif, "Colormap")
        raise GotoError('bad')  # python does not do goto. we are sorry.
    #
    # Attempt to deal with a missing StripByteCounts tag.
    if not TIFFFieldSet(tif, FIELD_STRIPBYTECOUNTS):
        #
        # Some manufacturers violate the spec by not giving
        # the size of the strips.  In this case, assume there
        # is one uncompressed strip of data.
        if (td.td_planarconfig == PLANARCONFIG_CONTIG and td.td_nstrips > 1) or (td.td_planarconfig == PLANARCONFIG_SEPARATE and td.td_nstrips != td.td_samplesperpixel):
            MissingRequired(tif, "StripByteCounts")
            raise GotoError('bad')  # python does not do goto. we are sorry.
        TIFFWarning(tif.tif_name, "TIFF directory is missing required \"%s\" field, calculating from imagelength", _TIFFFieldWithTag(tif,TIFFTAG_STRIPBYTECOUNTS).field_name)
        EstimateStripByteCounts(tif, dir, dircount)
        BYTECOUNTLOOKSBAD = True
        (td.td_stripbytecount[0] == 0 or \ (td.td_compression == COMPRESSION_NONE and \ td.td_stripbytecount[0] > TIFFGetFileSize(tif) - td.td_stripoffset[0]))
    elif td.td_nstrips == 1 and BYTECOUNTLOOKSBAD:
        #
        # Plexus (and others) sometimes give a value
        # of zero for a tag when they don't know what
        # the correct value is!  Try and handle the
        # simple case of estimating the size of a one
        # strip image.
        TIFFWarning(tif.tif_name, "Bogus \"%s\" field, ignoring and calculating from imagelength", _TIFFFieldWithTag(tif,TIFFTAG_STRIPBYTECOUNTS).field_name)
        EstimateStripByteCounts(tif, dir, dircount)
    if dir:
        _TIFFfree(dir)
    if not TIFFFieldSet(tif, FIELD_MAXSAMPLEVALUE):
        td.td_maxsamplevalue = ((1<<td.td_bitspersample)-1)
    #
    # Setup default compression scheme.
    if not TIFFFieldSet(tif, FIELD_COMPRESSION):
        TIFFSetField(tif, TIFFTAG_COMPRESSION, COMPRESSION_NONE)
    #
    # Some manufacturers make life difficult by writing
    # large amounts of uncompressed data as a single strip.
    # This is contrary to the recommendations of the spec.
    # The following makes an attempt at breaking such images
    # into strips closer to the recommended 8k bytes.  A
    # side effect, however, is that the RowsPerStrip tag
    # value may be changed.
    if td.td_nstrips == 1 and td.td_compression == COMPRESSION_NONE and (tif.tif_flags & (TIFF_STRIPCHOP|TIFF_ISTILED)) == TIFF_STRIPCHOP:
        ChopUpSingleUncompressedStrip(tif)
    #
    # Reinitialize i/o since we are starting on a new directory.
    tif.tif_row = (uint32) -1
    tif.tif_curstrip = (tstrip_t) -1
    tif.tif_col = (uint32) -1
    tif.tif_curtile = (ttile_t) -1
    tif.tif_tilesize = TIFFTileSize(tif)
    tif.tif_scanlinesize = TIFFScanlineSize(tif)
    return (1)
    bad:
        pass  # TODO(snake): port the rest of this
    if dir:
        _TIFFfree(dir)
    return (0)

void: "static" = None
def EstimateStripByteCounts(tif, dir, dircount):
    register TIFFDirEntry *dp
    td = &tif.tif_dir
    i: "uint16" = None

    if td.td_stripbytecount:
        _TIFFfree(td.td_stripbytecount)
    td.td_stripbytecount = (uint32*)
    CheckMalloc(tif, td.td_nstrips * len(uint32), "for \"StripByteCounts\" array")
    if td.td_compression != COMPRESSION_NONE:
        space = (len(TIFFHeader) + len(uint16) + (dircount * len(TIFFDirEntry)) + len(uint32))
        filesize = TIFFGetFileSize(tif)
        n: "uint16" = None

        # calculate amount of space used by indirect values
        while True:  # was: for(dp = dir, n = dircount; n > 0; n--, dp++)  TODO(snake): figure out what this loop does
            cc = dp.tdir_count*tiffDataWidth[dp.tdir_type]
            if cc > len(uint32):
                space += cc
        space = filesize - space
        if td.td_planarconfig == PLANARCONFIG_SEPARATE:
            space /= td.td_samplesperpixel
        for i in range(0, td.td_nstrips):
            td.td_stripbytecount[i] = space
        #
        # This gross hack handles the case were the offset to
        # the last strip is past the place where we think the strip
        # should begin.  Since a strip of data must be contiguous,
        # it's safe to assume that we've overestimated the amount
        # of data in the strip and trim this number back accordingly.
        i -= 1
        if ((td.td_stripoffset[i]+td.td_stripbytecount[i])) > filesize:
            td.td_stripbytecount[i] =
        filesize - td.td_stripoffset[i]
    else:
        rowbytes = TIFFScanlineSize(tif)
        rowsperstrip = td.td_imagelength/td.td_stripsperimage
        for i in range(0, td.td_nstrips):
            td.td_stripbytecount[i] = rowbytes*rowsperstrip
    TIFFSetFieldBit(tif, FIELD_STRIPBYTECOUNTS)
    if not TIFFFieldSet(tif, FIELD_ROWSPERSTRIP):
        td.td_rowsperstrip = td.td_imagelength

void: "static" = None
def MissingRequired(tif, tagname):
    TIFFError(tif.tif_name, "TIFF directory is missing required \"%s\" field", tagname)

#
# Check the count field of a directory
# entry against a known value.  The caller
# is expected to skip/ignore the tag if
# there is a mismatch.
int: "static" = None
def CheckDirCount(tif, dir, count):
    if count != dir.tdir_count:
        TIFFWarning(tif.tif_name, "incorrect count for field \"%s\" (%lu, expecting %lu); tag ignored", _TIFFFieldWithTag(tif, dir.tdir_tag).field_name, dir.tdir_count, count)
        return (0)
    return (1)

#
# Fetch a contiguous directory item.
tsize_t: "static" = None
def TIFFFetchData(tif, dir, cp):
    w = tiffDataWidth[dir.tdir_type]
    cc = dir.tdir_count * w

    if not isMapped(tif):
        if not SeekOK(tif, dir.tdir_offset):
            raise GotoError('bad')  # python does not do goto. we are sorry.
        if not ReadOK(tif, cp, cc):
            raise GotoError('bad')  # python does not do goto. we are sorry.
    else:
        if dir.tdir_offset + cc > tif.tif_size:
            raise GotoError('bad')  # python does not do goto. we are sorry.
        _TIFFmemcpy(cp, tif.tif_base + dir.tdir_offset, cc)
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
    return (cc)
    bad:
        pass  # TODO(snake): port the rest of this
    TIFFError(tif.tif_name, "Error fetching data for field \"%s\"", _TIFFFieldWithTag(tif, dir.tdir_tag).field_name)
    return ((tsize_t) 0)

#
# Fetch an ASCII item from the file.
tsize_t: "static" = None
def TIFFFetchString(tif, dir, cp):
    if dir.tdir_count <= 4:
        l = dir.tdir_offset
        if tif.tif_flags & TIFF_SWAB:
            TIFFSwabLong(l)
        _TIFFmemcpy(cp, l, dir.tdir_count)
        return (1)
    return (TIFFFetchData(tif, dir, cp))

#
# Convert numerator+denominator to float.
int: "static" = None
cvtRational(TIFF* tif, TIFFDirEntry* dir, uint32 num, uint32 denom, float* rv)
    if denom == 0:
        TIFFError(tif.tif_name, "%s: Rational with zero denominator (num = %lu)", _TIFFFieldWithTag(tif, dir.tdir_tag).field_name, num)
        return (0)
    else:
        if dir.tdir_type == TIFF_RATIONAL:
            *rv = (num / denom)
        else:
            *rv = (num / denom)
        return (1)

#
# Fetch a rational item from the file
# at offset off and return the value
# as a floating point number.
float: "static" = None
def TIFFFetchRational(tif, dir):
    l = [None] * 2  # was uint32[2]
    v: "float" = None

    return (not TIFFFetchData(tif, dir, l) or not cvtRational(tif, dir, l[0], l[1], v) ? 1.0 : v)

#
# Fetch a single floating point value
# from the offset field and return it
# as a native float.
float: "static" = None
def TIFFFetchFloat(tif, dir):
    l = TIFFExtractData(tif, dir.tdir_type, dir.tdir_offset)
    v = *(float*) l
    TIFFCvtIEEEFloatToNative(tif, 1, v)
    return (v)

#
# Fetch an array of BYTE or SBYTE values.
int: "static" = None
def TIFFFetchByteArray(tif, dir, v):
    if dir.tdir_count <= 4:
        #
        # Extract data from offset field.
        if tif.tif_header.tiff_magic == TIFF_BIGENDIAN:
            match dir.tdir_count:
                case 4:
                    v[3] = (dir.tdir_offset & 0xff)
                case 3:
                    v[2] = ((dir.tdir_offset >> 8) & 0xff)
                case 2:
                    v[1] = ((dir.tdir_offset >> 16) & 0xff)
                case 1:
                    v[0] = (dir.tdir_offset >> 24)
        else:
            match dir.tdir_count:
                case 4:
                    v[3] = (dir.tdir_offset >> 24)
                case 3:
                    v[2] = ((dir.tdir_offset >> 16) & 0xff)
                case 2:
                    v[1] = ((dir.tdir_offset >> 8) & 0xff)
                case 1:
                    v[0] = (dir.tdir_offset & 0xff)
        return (1)
    else:
        return (TIFFFetchData(tif, dir, v) != 0); /* XXX */

#
# Fetch an array of SHORT or SSHORT values.
int: "static" = None
def TIFFFetchShortArray(tif, dir, v):
    if dir.tdir_count <= 2:
        if tif.tif_header.tiff_magic == TIFF_BIGENDIAN:
            match dir.tdir_count:
                case 2:
                    v[1] = (dir.tdir_offset & 0xffff)
                case 1:
                    v[0] = (dir.tdir_offset >> 16)
        else:
            match dir.tdir_count:
                case 2:
                    v[1] = (dir.tdir_offset >> 16)
                case 1:
                    v[0] = (dir.tdir_offset & 0xffff)
        return (1)
    else:
        return (TIFFFetchData(tif, dir, v) != 0)

#
# Fetch a pair of SHORT or BYTE values.
int: "static" = None
def TIFFFetchShortPair(tif, dir):
    v = [None] * 2  # was uint16[2]
    ok = 0

    match dir.tdir_type:
        case TIFF_SHORT:
            case TIFF_SSHORT:
                ok = TIFFFetchShortArray(tif, dir, v)
        break
        case TIFF_BYTE:
            case TIFF_SBYTE:
                ok = TIFFFetchByteArray(tif, dir, v)
        break
    if ok:
        TIFFSetField(tif, dir.tdir_tag, v[0], v[1])
    return (ok)

#
# Fetch an array of LONG or SLONG values.
int: "static" = None
def TIFFFetchLongArray(tif, dir, v):
    if dir.tdir_count == 1:
        v[0] = dir.tdir_offset
        return (1)
    else:
        return (TIFFFetchData(tif, dir, v) != 0)

#
# Fetch an array of RATIONAL or SRATIONAL values.
int: "static" = None
def TIFFFetchRationalArray(tif, dir, v):
    ok = 0
    l: "uint32" = None

    l = CheckMalloc(tif, dir.tdir_count*tiffDataWidth[dir.tdir_type], "to fetch array of rationals")
    if l:
        if TIFFFetchData(tif, dir, l):
            i: "uint32" = None
            for i in range(0, dir.tdir_count):
                ok = cvtRational(tif, dir, l[2*i+0], l[2*i+1], v[i])
                if not ok:
                    break
        _TIFFfree(l)
    return (ok)

#
# Fetch an array of FLOAT values.
int: "static" = None
def TIFFFetchFloatArray(tif, dir, v):

    if dir.tdir_count == 1:
        v[0] = *(float*) dir.tdir_offset
        TIFFCvtIEEEFloatToNative(tif, dir.tdir_count, v)
        return (1)
    elif TIFFFetchData(tif, dir, v):
        TIFFCvtIEEEFloatToNative(tif, dir.tdir_count, v)
        return (1)
    else:
        return (0)

#
# Fetch an array of DOUBLE values.
int: "static" = None
def TIFFFetchDoubleArray(tif, dir, v):
    if TIFFFetchData(tif, dir, v):
        TIFFCvtIEEEDoubleToNative(tif, dir.tdir_count, v)
        return (1)
    else:
        return (0)

#
# Fetch an array of ANY values.  The actual values are
# returned as doubles which should be able hold all the
# types.  Yes, there really should be an tany_t to avoid
# this potential non-portability ...  Note in particular
# that we assume that the double return value vector is
# large enough to read in any fundamental type.  We use
# that vector as a buffer to read in the base type vector
# and then convert it in place to double (from end
# to front of course).
int: "static" = None
def TIFFFetchAnyArray(tif, dir, v):
    i: "int" = None

    match dir.tdir_type:
        case TIFF_BYTE:
            case TIFF_SBYTE:
                if not TIFFFetchByteArray(tif, dir, v):
                    return (0)
        if dir.tdir_type == TIFF_BYTE:
            vp = v
            while True:  # was: for(i = dir->tdir_count-1; i >= 0; i--)  TODO(snake): figure out what this loop does
                v[i] = vp[i]
        else:
            vp = v
            while True:  # was: for(i = dir->tdir_count-1; i >= 0; i--)  TODO(snake): figure out what this loop does
                v[i] = vp[i]
        break
        case TIFF_SHORT:
            case TIFF_SSHORT:
                if not TIFFFetchShortArray(tif, dir, v):
                    return (0)
        if dir.tdir_type == TIFF_SHORT:
            vp = v
            while True:  # was: for(i = dir->tdir_count-1; i >= 0; i--)  TODO(snake): figure out what this loop does
                v[i] = vp[i]
        else:
            vp = v
            while True:  # was: for(i = dir->tdir_count-1; i >= 0; i--)  TODO(snake): figure out what this loop does
                v[i] = vp[i]
        break
        case TIFF_LONG:
            case TIFF_SLONG:
                if not TIFFFetchLongArray(tif, dir, v):
                    return (0)
        if dir.tdir_type == TIFF_LONG:
            vp = v
            while True:  # was: for(i = dir->tdir_count-1; i >= 0; i--)  TODO(snake): figure out what this loop does
                v[i] = vp[i]
        else:
            vp = v
            while True:  # was: for(i = dir->tdir_count-1; i >= 0; i--)  TODO(snake): figure out what this loop does
                v[i] = vp[i]
        break
        case TIFF_RATIONAL:
            case TIFF_SRATIONAL:
                if not TIFFFetchRationalArray(tif, dir, v):
                    return (0)
        { float* vp = v
        while True:  # was: for(i = dir->tdir_count-1; i >= 0; i--)  TODO(snake): figure out what this loop does
            v[i] = vp[i]
    break
    case TIFF_FLOAT:
        if not TIFFFetchFloatArray(tif, dir, v):
            return (0)
    { float* vp = v
    while True:  # was: for(i = dir->tdir_count-1; i >= 0; i--)  TODO(snake): figure out what this loop does
        v[i] = vp[i]
break
case TIFF_DOUBLE:
    return (TIFFFetchDoubleArray(tif, dir, v))
case _:
    # TIFF_NOTYPE
    # TIFF_ASCII
    # TIFF_UNDEFINED
    def TIFFError(tif, field_name): ...
return (0)
return (1)

#
# Fetch a tag that is not handled by special case code.
int: "static" = None
def TIFFFetchNormalTag(tif, dp):
    mesg = "to fetch tag value"
    ok = 0
    fip = _TIFFFieldWithTag(tif, dp.tdir_tag)

    if dp.tdir_count > 1:
        { /* array of values */
    cp = None

    match dp.tdir_type:
        case TIFF_BYTE:
            case TIFF_SBYTE:
                # NB: always expand BYTE values to shorts
                cp = CheckMalloc(tif, dp.tdir_count * len(uint16), mesg)
        ok = cp and TIFFFetchByteArray(tif, dp, cp)
        break
        case TIFF_SHORT:
            case TIFF_SSHORT:
                cp = CheckMalloc(tif, dp.tdir_count * len(uint16), mesg)
        ok = cp and TIFFFetchShortArray(tif, dp, cp)
        break
        case TIFF_LONG:
            case TIFF_SLONG:
                cp = CheckMalloc(tif, dp.tdir_count * len(uint32), mesg)
        ok = cp and TIFFFetchLongArray(tif, dp, cp)
        break
        case TIFF_RATIONAL:
            case TIFF_SRATIONAL:
                cp = CheckMalloc(tif, dp.tdir_count * len(float), mesg)
        ok = cp and TIFFFetchRationalArray(tif, dp, cp)
        break
        case TIFF_FLOAT:
            cp = CheckMalloc(tif, dp.tdir_count * len(float), mesg)
        ok = cp and TIFFFetchFloatArray(tif, dp, cp)
        break
        case TIFF_DOUBLE:
            cp = CheckMalloc(tif, dp.tdir_count * len(double), mesg)
        ok = cp and TIFFFetchDoubleArray(tif, dp, cp)
        break
        case TIFF_ASCII:
            case TIFF_UNDEFINED:
                /* bit of a cheat... */
        #
        # Some vendors write strings w/o the trailing
        # NULL byte, so always append one just in case.
        cp = CheckMalloc(tif, dp.tdir_count+1, mesg)
        if (ok = (cp and TIFFFetchString(tif, dp, cp))) != 0:
            cp[dp.tdir_count] = '\0'
            /* XXX */
        break
    if ok:
        ok = (fip.field_passcount ? TIFFSetField(tif, dp.tdir_tag, dp.tdir_count, cp) : TIFFSetField(tif, dp.tdir_tag, cp))
    if cp != None:
        _TIFFfree(cp)
elif CheckDirCount(tif, dp, 1):
    { /* singleton value */
match dp.tdir_type:
    case TIFF_BYTE:
        case TIFF_SBYTE:
            case TIFF_SHORT:
                case TIFF_SSHORT:
                    #
                    # If the tag is also acceptable as a LONG or SLONG
                    # then TIFFSetField will expect an uint32 parameter
                    # passed to it (through varargs).  Thus, for machines
                    # where sizeof (int) != sizeof (uint32) we must do
                    # a careful check here.  It's hard to say if this
                    # is worth optimizing.
                    #
                    # NB: We use TIFFFieldWithTag here knowing that
                    # it returns us the first entry in the table
                    # for the tag and that that entry is for the
                    # widest potential data type the tag may have.
                    { TIFFDataType type = fip.field_type
    if type != TIFF_LONG and type != TIFF_SLONG:
        v = (uint16)
        TIFFExtractData(tif, dp.tdir_type, dp.tdir_offset)
        ok = (fip.field_passcount ? TIFFSetField(tif, dp.tdir_tag, 1, v) : TIFFSetField(tif, dp.tdir_tag, v))
        break
# fall thru...
case TIFF_LONG:
    case TIFF_SLONG:
        { uint32 v32 =
def TIFFExtractData(tif, tdir_offset): ...
ok = (fip.field_passcount ? TIFFSetField(tif, dp.tdir_tag, 1, v32) : TIFFSetField(tif, dp.tdir_tag, v32))
break
case TIFF_RATIONAL:
    case TIFF_SRATIONAL:
        case TIFF_FLOAT:
            { float v = (dp.tdir_type == TIFF_FLOAT ? TIFFFetchFloat(tif, dp) : TIFFFetchRational(tif, dp))
# This code causes ee-gcc to bomb with an internal compiler error when optimizations
# are turned on - luckily Renderware doesn't seem to use whatever the result is,
# even though this code gets executed while loading TIFFs!
# #if !(defined(__GNUC__) && defined(SKY))
ok = (fip.field_passcount ? TIFFSetField(tif, dp.tdir_tag, 1, v) : TIFFSetField(tif, dp.tdir_tag, v))
# #endif

break
case TIFF_DOUBLE:
    { double v
ok = (TIFFFetchDoubleArray(tif, dp, v) and (fip.field_passcount ? TIFFSetField(tif, dp.tdir_tag, 1, v) : TIFFSetField(tif, dp.tdir_tag, v)) )
break
case TIFF_ASCII:
    case TIFF_UNDEFINED:
        /* bit of a cheat... */
{ char c[2]
if (ok = (TIFFFetchString(tif, dp, c) != 0)) != 0:
    c[1] = '\0'
    /* XXX paranoid */
    ok = TIFFSetField(tif, dp.tdir_tag, c)
break
return (ok)

NITEMS = lambda x: (len(x) / len(x[0]))
#
# Fetch samples/pixel short values for
# the specified tag and verify that
# all values are the same.
int: "static" = None
def TIFFFetchPerSampleShorts(tif, dir, pl):
    samples = tif.tif_dir.td_samplesperpixel
    status = 0

    if CheckDirCount(tif, dir, samples):
        buf = [None] * 10  # was uint16[10]
        v = buf

        if samples > NITEMS(buf):
            v = _TIFFmalloc(samples * len(uint16))
        if TIFFFetchShortArray(tif, dir, v):
            i: "int" = None
            for i in range(1, samples):
                if v[i] != v[0]:
                    TIFFError(tif.tif_name, "Cannot handle different per-sample values for field \"%s\"", _TIFFFieldWithTag(tif, dir.tdir_tag).field_name)
                    raise GotoError('bad')  # python does not do goto. we are sorry.
            *pl = v[0]
            status = 1
        bad:
            pass  # TODO(snake): port the rest of this
        if v != buf:
            _TIFFfree(v)
    return (status)

#
# Fetch samples/pixel ANY values for
# the specified tag and verify that
# all values are the same.
int: "static" = None
def TIFFFetchPerSampleAnys(tif, dir, pl):
    samples = tif.tif_dir.td_samplesperpixel
    status = 0

    if CheckDirCount(tif, dir, samples):
        buf = [None] * 10  # was double[10]
        v = buf

        if samples > NITEMS(buf):
            v = _TIFFmalloc(samples * len(double))
        if TIFFFetchAnyArray(tif, dir, v):
            i: "int" = None
            for i in range(1, samples):
                if v[i] != v[0]:
                    TIFFError(tif.tif_name, "Cannot handle different per-sample values for field \"%s\"", _TIFFFieldWithTag(tif, dir.tdir_tag).field_name)
                    raise GotoError('bad')  # python does not do goto. we are sorry.
            *pl = v[0]
            status = 1
        bad:
            pass  # TODO(snake): port the rest of this
        if v != buf:
            _TIFFfree(v)
    return (status)
# #undef NITEMS

#
# Fetch a set of offsets or lengths.
# While this routine says "strips",
# in fact it's also used for tiles.
int: "static" = None
def TIFFFetchStripThing(tif, dir, nstrips, lpp):
    register uint32* lp
    status: "int" = None

    if not CheckDirCount(tif, dir, nstrips):
        return (0)
    #
    # Allocate space for strip information.
    if *lpp == None and (*lpp = CheckMalloc(tif, nstrips * len(uint32), "for strip array")) == None:
        return (0)
    lp = *lpp
    if dir.tdir_type == TIFF_SHORT:
        #
        # Handle uint16->uint32 expansion.
        dp = CheckMalloc(tif, dir.tdir_count* len(uint16), "to fetch strip tag")
        if dp == None:
            return (0)
        if (status = TIFFFetchShortArray(tif, dir, dp)) != 0:
            wp = dp
            while nstrips -= 1 > 0:
                *lp += 1 = *wp += 1
        _TIFFfree(dp)
    else:
        status = TIFFFetchLongArray(tif, dir, lp)
    return (status)

NITEMS = lambda x: (len(x) / len(x[0]))
#
# Fetch and set the ExtraSamples tag.
int: "static" = None
def TIFFFetchExtraSamples(tif, dir):
    buf = [None] * 10  # was uint16[10]
    v = buf
    status: "int" = None

    if dir.tdir_count > NITEMS(buf):
        v = _TIFFmalloc(dir.tdir_count * len(uint16))
    if dir.tdir_type == TIFF_BYTE:
        status = TIFFFetchByteArray(tif, dir, v)
    else:
        status = TIFFFetchShortArray(tif, dir, v)
    if status:
        status = TIFFSetField(tif, dir.tdir_tag, dir.tdir_count, v)
    if v != buf:
        _TIFFfree(v)
    return (status)
# #undef NITEMS

# #ifdef COLORIMETRY_SUPPORT
#
# Fetch and set the RefBlackWhite tag.
int: "static" = None
def TIFFFetchRefBlackWhite(tif, dir):
    mesg = "for \"ReferenceBlackWhite\" array"
    cp: "char" = None
    ok: "int" = None

    if dir.tdir_type == TIFF_RATIONAL:
        return (TIFFFetchNormalTag(tif, dir))
    #
    # Handle LONG's for backward compatibility.
    cp = CheckMalloc(tif, dir.tdir_count * len(uint32), mesg)
    if (ok = (cp and TIFFFetchLongArray(tif, dir, cp))) != 0:
        fp = (float*)
        CheckMalloc(tif, dir.tdir_count * len(float), mesg)
        if (ok = (fp != None)) != 0:
            i: "uint32" = None
            for i in range(0, dir.tdir_count):
                fp[i] = (cp)[i]
            ok = TIFFSetField(tif, dir.tdir_tag, fp)
            _TIFFfree(fp)
    if cp:
        _TIFFfree(cp)
    return (ok)
# #endif

#
# Replace a single strip (tile) of uncompressed data by
# multiple strips (tiles), each approximately 8Kbytes.
# This is useful for dealing with large images or
# for dealing with machines with a limited amount
# memory.
void: "static" = None
def ChopUpSingleUncompressedStrip(tif):
    td = &tif.tif_dir
    bytecount = td.td_stripbytecount[0]
    offset = td.td_stripoffset[0]
    rowbytes = TIFFVTileSize(tif, 1), stripbytes
    tstrip_t strip, nstrips, rowsperstrip
    newcounts: "uint32" = None
    newoffsets: "uint32" = None

    #
    # Make the rows hold at least one
    # scanline, but fill 8k if possible.
    if rowbytes > 8192:
        stripbytes = rowbytes
        rowsperstrip = 1
    else:
        rowsperstrip = 8192 / rowbytes
        stripbytes = rowbytes * rowsperstrip
    # never increase the number of strips in an image
    if rowsperstrip >= td.td_rowsperstrip:
        return
    nstrips = TIFFhowmany(bytecount, stripbytes)
    newcounts = CheckMalloc(tif, nstrips * len(uint32), "for chopped \"StripByteCounts\" array")
    newoffsets = CheckMalloc(tif, nstrips * len(uint32), "for chopped \"StripOffsets\" array")
    if newcounts == None or newoffsets == None:
        #
        # Unable to allocate new strip information, give
        # up and use the original one strip information.
        if newcounts != None:
            _TIFFfree(newcounts)
        if newoffsets != None:
            _TIFFfree(newoffsets)
        return
    #
    # Fill the strip information arrays with
    # new bytecounts and offsets that reflect
    # the broken-up format.
    for strip in range(0, nstrips):
        if stripbytes > bytecount:
            stripbytes = bytecount
        newcounts[strip] = stripbytes
        newoffsets[strip] = offset
        offset += stripbytes
        bytecount -= stripbytes
    #
    # Replace old single strip info with multi-strip info.
    td.td_stripsperimage = td.td_nstrips = nstrips
    TIFFSetField(tif, TIFFTAG_ROWSPERSTRIP, rowsperstrip)

    _TIFFfree(td.td_stripbytecount)
    _TIFFfree(td.td_stripoffset)
    td.td_stripbytecount = newcounts
    td.td_stripoffset = newoffsets
