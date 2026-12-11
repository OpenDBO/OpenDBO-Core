# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_write.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_write.c` (660 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_write.c#1 $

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
# Scanline-oriented Write Support
from tiffiop import *  # noqa: F403 (it is fine)
import stdio  # surely this is on PyPI

REWRITE_HACK = True

STRIPINCR = 20 /* expansion factor on strip array */

WRITECHECKSTRIPS = lambda tif, module: None
(((tif).tif_flags&TIFF_BEENWRITING) or TIFFWriteCheck((tif),0,module))
WRITECHECKTILES = lambda tif, module: None
(((tif).tif_flags&TIFF_BEENWRITING) or TIFFWriteCheck((tif),1,module))
BUFFERCHECK = lambda tif: None
((((tif).tif_flags & TIFF_BUFFERSETUP) and tif.tif_rawdata) or \ TIFFWriteBufferSetup((tif), None, (tsize_t) -1))

def TIFFGrowStrips(arg0, int, char) -> "int": ...
def TIFFAppendToStrip(arg0, tstrip_t, tidata_t, tsize_t) -> "int": ...
def TIFFSetupStrips(arg0) -> "int": ...

int
def TIFFWriteScanline(tif, buf, row, sample):
    module = "TIFFWriteScanline"
    register TIFFDirectory *td
    int status, imagegrew = 0
    strip: "tstrip_t" = None

    if not WRITECHECKSTRIPS(tif, module):
        return (-1)
    #
    # Handle delayed allocation of data buffer.  This
    # permits it to be sized more intelligently (using
    # directory information).
    if not BUFFERCHECK(tif):
        return (-1)
    td = tif.tif_dir
    #
    # Extend image length if needed
    # (but only for PlanarConfig=1).
    if row >= td.td_imagelength:
        { /* extend image */
    if td.td_planarconfig == PLANARCONFIG_SEPARATE:
        TIFFError(tif.tif_name, "Can not change \"ImageLength\" when using separate planes")
        return (-1)
    td.td_imagelength = row+1
    imagegrew = 1
#
# Calculate strip and check for crossings.
if td.td_planarconfig == PLANARCONFIG_SEPARATE:
    if sample >= td.td_samplesperpixel:
        TIFFError(tif.tif_name, "%d: Sample out of range, max %d", sample, td.td_samplesperpixel)
        return (-1)
    strip = sample*td.td_stripsperimage + row/td.td_rowsperstrip
else:
    strip = row / td.td_rowsperstrip
if strip != tif.tif_curstrip:
    #
    # Changing strips -- flush any data present.
    if not TIFFFlushData(tif):
        return (-1)
    tif.tif_curstrip = strip
    #
    # Watch out for a growing image.  The value of
    # strips/image will initially be 1 (since it
    # can't be deduced until the imagelength is known).
    if strip >= td.td_stripsperimage and imagegrew:
        td.td_stripsperimage =
    TIFFhowmany(td.td_imagelength,td.td_rowsperstrip)
    tif.tif_row =
    (strip % td.td_stripsperimage) * td.td_rowsperstrip
    if (tif.tif_flags & TIFF_CODERSETUP) == 0:
        if not (*tif.tif_setupencode)(tif):
            return (-1)
        tif.tif_flags |= TIFF_CODERSETUP
    if not (*tif.tif_preencode)(tif, sample):
        return (-1)
    tif.tif_flags |= TIFF_POSTENCODE
#
# Check strip array to make sure there's space.
# We don't support dynamically growing files that
# have data organized in separate bitplanes because
# it's too painful.  In that case we require that
# the imagelength be set properly before the first
# write (so that the strips array will be fully
# allocated above).
if strip >= td.td_nstrips and not TIFFGrowStrips(tif, 1, module):
    return (-1)
#
# Ensure the write is either sequential or at the
# beginning of a strip (or that we can randomly
# access the data -- i.e. no encoding).
if row != tif.tif_row:
    if row < tif.tif_row:
        #
        # Moving backwards within the same strip:
        # backup to the start and then decode
        # forward (below).
        tif.tif_row = (strip % td.td_stripsperimage) *
        td.td_rowsperstrip
        tif.tif_rawcp = tif.tif_rawdata
    #
    # Seek forward to the desired row.
    if not (*tif.tif_seek)(tif, row - tif.tif_row):
        return (-1)
    tif.tif_row = row
status = (*tif.tif_encoderow)(tif, buf, tif.tif_scanlinesize, sample)
tif.tif_row += 1
return (status)

#
# Encode the supplied data and write it to the
# specified strip.  There must be space for the
# data; we don't check if strips overlap!
#
# NB: Image length must be setup before writing.
tsize_t
def TIFFWriteEncodedStrip(tif, strip, data, cc):
    module = "TIFFWriteEncodedStrip"
    td = &tif.tif_dir
    sample: "tsample_t" = None

    if not WRITECHECKSTRIPS(tif, module):
        return ((tsize_t) -1)
    #
    # Check strip array to make sure there's space.
    # We don't support dynamically growing files that
    # have data organized in separate bitplanes because
    # it's too painful.  In that case we require that
    # the imagelength be set properly before the first
    # write (so that the strips array will be fully
    # allocated above).
    if strip >= td.td_nstrips:
        if td.td_planarconfig == PLANARCONFIG_SEPARATE:
            TIFFError(tif.tif_name, "Can not grow image by strips when using separate planes")
            return ((tsize_t) -1)
        if not TIFFGrowStrips(tif, 1, module):
            return ((tsize_t) -1)
        td.td_stripsperimage =
        TIFFhowmany(td.td_imagelength, td.td_rowsperstrip)
    #
    # Handle delayed allocation of data buffer.  This
    # permits it to be sized according to the directory
    # info.
    if not BUFFERCHECK(tif):
        return ((tsize_t) -1)
    tif.tif_curstrip = strip
    tif.tif_row = (strip % td.td_stripsperimage) * td.td_rowsperstrip
    if (tif.tif_flags & TIFF_CODERSETUP) == 0:
        if not (*tif.tif_setupencode)(tif):
            return ((tsize_t) -1)
        tif.tif_flags |= TIFF_CODERSETUP

    # #ifdef REWRITE_HACK  (preprocessor? i barely know her)
    tif.tif_rawcc = 0
    tif.tif_rawcp = tif.tif_rawdata

    if td.td_stripbytecount[strip] > 0:
        # if we are writing over existing tiles, zero length.
        td.td_stripbytecount[strip] = 0

        # this forces TIFFAppendToStrip() to do a seek
        tif.tif_curoff = 0
    # #endif

    tif.tif_flags &= ~TIFF_POSTENCODE
    sample = (strip / td.td_stripsperimage)
    if not (*tif.tif_preencode)(tif, sample):
        return ((tsize_t) -1)
    if not (*tif.tif_encodestrip)(tif, data, cc, sample):
        return ((tsize_t) 0)
    if not (*tif.tif_postencode)(tif):
        return ((tsize_t) -1)
    if not isFillOrder(tif, td.td_fillorder) and (tif.tif_flags & TIFF_NOBITREV) == 0:
        TIFFReverseBits(tif.tif_rawdata, tif.tif_rawcc)
    if tif.tif_rawcc > 0 and not TIFFAppendToStrip(tif, strip, tif.tif_rawdata, tif.tif_rawcc):
        return ((tsize_t) -1)
    tif.tif_rawcc = 0
    tif.tif_rawcp = tif.tif_rawdata
    return (cc)

#
# Write the supplied data to the specified strip.
# There must be space for the data; we don't check
# if strips overlap!
#
# NB: Image length must be setup before writing.
tsize_t
def TIFFWriteRawStrip(tif, strip, data, cc):
    module = "TIFFWriteRawStrip"
    td = &tif.tif_dir

    if not WRITECHECKSTRIPS(tif, module):
        return ((tsize_t) -1)
    #
    # Check strip array to make sure there's space.
    # We don't support dynamically growing files that
    # have data organized in separate bitplanes because
    # it's too painful.  In that case we require that
    # the imagelength be set properly before the first
    # write (so that the strips array will be fully
    # allocated above).
    if strip >= td.td_nstrips:
        if td.td_planarconfig == PLANARCONFIG_SEPARATE:
            TIFFError(tif.tif_name, "Can not grow image by strips when using separate planes")
            return ((tsize_t) -1)
        #
        # Watch out for a growing image.  The value of
        # strips/image will initially be 1 (since it
        # can't be deduced until the imagelength is known).
        if strip >= td.td_stripsperimage:
            td.td_stripsperimage =
        TIFFhowmany(td.td_imagelength,td.td_rowsperstrip)
        if not TIFFGrowStrips(tif, 1, module):
            return ((tsize_t) -1)
    tif.tif_curstrip = strip
    tif.tif_row = (strip % td.td_stripsperimage) * td.td_rowsperstrip
    return (TIFFAppendToStrip(tif, strip, data, cc) ? cc : (tsize_t) -1)

#
# Write and compress a tile of data.  The
# tile is selected by the (x,y,z,s) coordinates.
tsize_t
def TIFFWriteTile(tif, buf, x, y, z, s):
    if not TIFFCheckTile(tif, x, y, z, s):
        return (-1)
    #
    # NB: A tile size of -1 is used instead of tif_tilesize knowing
    # that TIFFWriteEncodedTile will clamp this to the tile size.
    # This is done because the tile size may not be defined until
    # after the output buffer is setup in TIFFWriteBufferSetup.
    return (TIFFWriteEncodedTile(tif, TIFFComputeTile(tif, x, y, z, s), buf, (tsize_t) -1))

#
# Encode the supplied data and write it to the
# specified tile.  There must be space for the
# data.  The function clamps individual writes
# to a tile to the tile size, but does not (and
# can not) check that multiple writes to the same
# tile do not write more than tile size data.
#
# NB: Image length must be setup before writing; this
# interface does not support automatically growing
# the image on each write (as TIFFWriteScanline does).
tsize_t
def TIFFWriteEncodedTile(tif, tile, data, cc):
    module = "TIFFWriteEncodedTile"
    td: "TIFFDirectory" = None
    sample: "tsample_t" = None

    if not WRITECHECKTILES(tif, module):
        return ((tsize_t) -1)
    td = tif.tif_dir
    if tile >= td.td_nstrips:
        TIFFError(module, "%s: Tile %lu out of range, max %lu", tif.tif_name, tile, td.td_nstrips)
        return ((tsize_t) -1)
    #
    # Handle delayed allocation of data buffer.  This
    # permits it to be sized more intelligently (using
    # directory information).
    if not BUFFERCHECK(tif):
        return ((tsize_t) -1)
    tif.tif_curtile = tile

    # #ifdef REWRITE_HACK
    tif.tif_rawcc = 0
    tif.tif_rawcp = tif.tif_rawdata

    if td.td_stripbytecount[tile] > 0:
        # if we are writing over existing tiles, zero length.
        td.td_stripbytecount[tile] = 0

        # this forces TIFFAppendToStrip() to do a seek
        tif.tif_curoff = 0
    # #endif

    #
    # Compute tiles per row & per column to compute
    # current row and column
    tif.tif_row = (tile % TIFFhowmany(td.td_imagelength, td.td_tilelength))
    * td.td_tilelength
    tif.tif_col = (tile % TIFFhowmany(td.td_imagewidth, td.td_tilewidth))
    * td.td_tilewidth

    if (tif.tif_flags & TIFF_CODERSETUP) == 0:
        if not (*tif.tif_setupencode)(tif):
            return ((tsize_t) -1)
        tif.tif_flags |= TIFF_CODERSETUP
    tif.tif_flags &= ~TIFF_POSTENCODE
    sample = (tile/td.td_stripsperimage)
    if not (*tif.tif_preencode)(tif, sample):
        return ((tsize_t) -1)
    #
    # Clamp write amount to the tile size.  This is mostly
    # done so that callers can pass in some large number
    # (e.g. -1) and have the tile size used instead.
    if cc < 1 or cc > tif.tif_tilesize:
        cc = tif.tif_tilesize
    if not (*tif.tif_encodetile)(tif, data, cc, sample):
        return ((tsize_t) 0)
    if not (*tif.tif_postencode)(tif):
        return ((tsize_t) -1)
    if not isFillOrder(tif, td.td_fillorder) and (tif.tif_flags & TIFF_NOBITREV) == 0:
        TIFFReverseBits(tif.tif_rawdata, tif.tif_rawcc)
    if tif.tif_rawcc > 0 and not TIFFAppendToStrip(tif, tile, tif.tif_rawdata, tif.tif_rawcc):
        return ((tsize_t) -1)
    tif.tif_rawcc = 0
    tif.tif_rawcp = tif.tif_rawdata
    return (cc)

#
# Write the supplied data to the specified strip.
# There must be space for the data; we don't check
# if strips overlap!
#
# NB: Image length must be setup before writing; this
# interface does not support automatically growing
# the image on each write (as TIFFWriteScanline does).
tsize_t
def TIFFWriteRawTile(tif, tile, data, cc):
    module = "TIFFWriteRawTile"

    if not WRITECHECKTILES(tif, module):
        return ((tsize_t) -1)
    if tile >= tif.tif_dir.td_nstrips:
        TIFFError(module, "%s: Tile %lu out of range, max %lu", tif.tif_name, tile, tif.tif_dir.td_nstrips)
        return ((tsize_t) -1)
    return (TIFFAppendToStrip(tif, tile, data, cc) ? cc : (tsize_t) -1)

isUnspecified = lambda tif, f: None
(TIFFFieldSet(tif,f) and (tif).tif_dir.td_imagelength == 0)

int: "static" = None
def TIFFSetupStrips(tif):
    td = &tif.tif_dir

    if isTiled(tif):
        td.td_stripsperimage =
    isUnspecified(tif, FIELD_TILEDIMENSIONS) ?
    td.td_samplesperpixel : TIFFNumberOfTiles(tif)
    else:
        td.td_stripsperimage =
    isUnspecified(tif, FIELD_ROWSPERSTRIP) ?
    td.td_samplesperpixel : TIFFNumberOfStrips(tif)
    td.td_nstrips = td.td_stripsperimage
    if td.td_planarconfig == PLANARCONFIG_SEPARATE:
        td.td_stripsperimage /= td.td_samplesperpixel
    td.td_stripoffset = (uint32 *)
    _TIFFmalloc(td.td_nstrips * len(uint32))
    td.td_stripbytecount = (uint32 *)
    _TIFFmalloc(td.td_nstrips * len(uint32))
    if td.td_stripoffset == None or td.td_stripbytecount == None:
        return (0)
    #
    # Place data at the end-of-file
    # (by setting offsets to zero).
    _TIFFmemset(td.td_stripoffset, 0, td.td_nstrips*len(uint32))
    _TIFFmemset(td.td_stripbytecount, 0, td.td_nstrips*len(uint32))
    TIFFSetFieldBit(tif, FIELD_STRIPOFFSETS)
    TIFFSetFieldBit(tif, FIELD_STRIPBYTECOUNTS)
    return (1)
# #undef isUnspecified

#
# Verify file is writable and that the directory
# information is setup properly.  In doing the latter
# we also "freeze" the state of the directory so
# that important information is not changed.
int
def TIFFWriteCheck(tif, tiles, module):
    if tif.tif_mode == O_RDONLY:
        TIFFError(module, "%s: File not open for writing", tif.tif_name)
        return (0)
    if tiles ^ isTiled(tif):
        TIFFError(tif.tif_name, tiles ? "Can not write tiles to a stripped image" : "Can not write scanlines to a tiled image")
        return (0)
    #
    # On the first write verify all the required information
    # has been setup and initialize any data structures that
    # had to wait until directory information was set.
    # Note that a lot of our work is assumed to remain valid
    # because we disallow any of the important parameters
    # from changing after we start writing (i.e. once
    # TIFF_BEENWRITING is set, TIFFSetField will only allow
    # the image's length to be changed).
    if not TIFFFieldSet(tif, FIELD_IMAGEDIMENSIONS):
        TIFFError(module, "%s: Must set \"ImageWidth\" before writing data", tif.tif_name)
        return (0)
    if not TIFFFieldSet(tif, FIELD_PLANARCONFIG):
        TIFFError(module, "%s: Must set \"PlanarConfiguration\" before writing data", tif.tif_name)
        return (0)
    if tif.tif_dir.td_stripoffset == None and not TIFFSetupStrips(tif):
        tif.tif_dir.td_nstrips = 0
        TIFFError(module, "%s: No space for %s arrays", tif.tif_name, isTiled(tif) ? "tile" : "strip")
        return (0)
    tif.tif_tilesize = TIFFTileSize(tif)
    tif.tif_scanlinesize = TIFFScanlineSize(tif)
    tif.tif_flags |= TIFF_BEENWRITING
    return (1)

#
# Setup the raw data buffer used for encoding.
int
def TIFFWriteBufferSetup(tif, bp, size):
    module = "TIFFWriteBufferSetup"

    if tif.tif_rawdata:
        if tif.tif_flags & TIFF_MYBUFFER:
            _TIFFfree(tif.tif_rawdata)
            tif.tif_flags &= ~TIFF_MYBUFFER
        tif.tif_rawdata = None
    if size == (tsize_t) -1:
        size = (isTiled(tif) ? tif.tif_tilesize : tif.tif_scanlinesize)
        #
        # Make raw data buffer at least 8K
        if size < 8*1024:
            size = 8*1024
        bp = None
        /* NB: force malloc */
    if bp == None:
        bp = _TIFFmalloc(size)
        if bp == None:
            TIFFError(module, "%s: No space for output buffer", tif.tif_name)
            return (0)
        tif.tif_flags |= TIFF_MYBUFFER
    else:
        tif.tif_flags &= ~TIFF_MYBUFFER
    tif.tif_rawdata = bp
    tif.tif_rawdatasize = size
    tif.tif_rawcc = 0
    tif.tif_rawcp = tif.tif_rawdata
    tif.tif_flags |= TIFF_BUFFERSETUP
    return (1)

#
# Grow the strip data structures by delta strips.
int: "static" = None
def TIFFGrowStrips(tif, delta, module):
    td = &tif.tif_dir

    RWFUNCTION(RWSTRING("TIFFGrowStrips"))
    RWASSERT(td.td_planarconfig == PLANARCONFIG_CONTIG)
    td.td_stripoffset = _TIFFrealloc(td.td_stripoffset, (td.td_nstrips + delta) * len(uint32))
    td.td_stripbytecount = _TIFFrealloc(td.td_stripbytecount, (td.td_nstrips + delta) * len(uint32))
    if td.td_stripoffset == None or td.td_stripbytecount == None:
        td.td_nstrips = 0
        TIFFError(module, "%s: No space to expand strip arrays", tif.tif_name)
        RWRETURN (0)
    _TIFFmemset(td.td_stripoffset+td.td_nstrips, 0, delta*len(uint32))
    _TIFFmemset(td.td_stripbytecount+td.td_nstrips, 0, delta*len(uint32))
    td.td_nstrips += delta
    RWRETURN (1)

#
# Append the data to the specified strip.
#
# NB: We don't check that there's space in the
# file (i.e. that strips do not overlap).
int: "static" = None
def TIFFAppendToStrip(tif, strip, data, cc):
    td = &tif.tif_dir
    module = "TIFFAppendToStrip"

    if td.td_stripoffset[strip] == 0 or tif.tif_curoff == 0:
        #
        # No current offset, set the current strip.
        if td.td_stripoffset[strip] != 0:
            if not SeekOK(tif, td.td_stripoffset[strip]):
                TIFFError(module, "%s: Seek error at scanline %lu", tif.tif_name, tif.tif_row)
                return (0)
        else:
            td.td_stripoffset[strip] =
        TIFFSeekFile(tif, (toff_t) 0, SEEK_END)
        tif.tif_curoff = td.td_stripoffset[strip]
    if not WriteOK(tif, data, cc):
        TIFFError(module, "%s: Write error at scanline %lu", tif.tif_name, tif.tif_row)
        return (0)
    tif.tif_curoff += cc
    td.td_stripbytecount[strip] += cc
    return (1)

#
# Internal version of TIFFFlushData that can be
# called by ``encodestrip routines'' w/o concern
# for infinite recursion.
int
def TIFFFlushData1(tif):
    if tif.tif_rawcc > 0:
        if not isFillOrder(tif, tif.tif_dir.td_fillorder) and (tif.tif_flags & TIFF_NOBITREV) == 0:
            TIFFReverseBits(tif.tif_rawdata, tif.tif_rawcc)
        if not TIFFAppendToStrip(tif, isTiled(tif) ? tif.tif_curtile : tif.tif_curstrip, tif.tif_rawdata, tif.tif_rawcc):
            return (0)
        tif.tif_rawcc = 0
        tif.tif_rawcp = tif.tif_rawdata
    return (1)

#
# Set the current write offset.  This should only be
# used to set the offset to a known previous location
# (very carefully), or to 0 so that the next write gets
# appended to the end of the file.
void
def TIFFSetWriteOffset(tif, off):
    tif.tif_curoff = off
