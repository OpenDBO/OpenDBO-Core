# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_read.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_read.c` (635 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_read.c#1 $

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
# Scanline-oriented Read Support
from tiffiop import *  # noqa: F403 (it is fine)
import stdio  # surely this is on PyPI

def TIFFFillStrip(arg0, tstrip_t) -> "int": ...
def TIFFFillTile(arg0, ttile_t) -> "int": ...
def TIFFStartStrip(arg0, tstrip_t) -> "int": ...
def TIFFStartTile(arg0, ttile_t) -> "int": ...
def TIFFCheckRead(arg0, int) -> "int": ...

NOSTRIP = ((tstrip_t) -1) /* undefined state */
NOTILE = ((ttile_t) -1) /* undefined state */

#
# Seek to a random row+sample in a file.
int: "static" = None
def TIFFSeek(tif, row, sample):
    td = &tif.tif_dir
    strip: "tstrip_t" = None

    if row >= td.td_imagelength:
        { /* out of range */
    TIFFError(tif.tif_name, "%lu: Row out of range, max %lu", row, td.td_imagelength)
    return (0)
if td.td_planarconfig == PLANARCONFIG_SEPARATE:
    if sample >= td.td_samplesperpixel:
        TIFFError(tif.tif_name, "%lu: Sample out of range, max %lu", sample, td.td_samplesperpixel)
        return (0)
    strip = sample*td.td_stripsperimage + row/td.td_rowsperstrip
else:
    strip = row / td.td_rowsperstrip
if strip != tif.tif_curstrip:
    { /* different strip, refill */
if not TIFFFillStrip(tif, strip):
    return (0)
elif row < tif.tif_row:
    #
    # Moving backwards within the same strip: backup
    # to the start and then decode forward (below).
    #
    # NB: If you're planning on lots of random access within a
    # strip, it's better to just read and decode the entire
    # strip, and then access the decoded data in a random fashion.
    if not TIFFStartStrip(tif, strip):
        return (0)
if row != tif.tif_row:
    #
    # Seek forward to the desired row.
    if not (*tif.tif_seek)(tif, row - tif.tif_row):
        return (0)
    tif.tif_row = row
return (1)

int
def TIFFReadScanline(tif, buf, row, sample):
    e: "int" = None

    if not TIFFCheckRead(tif, 0):
        return (-1)
    if (e = TIFFSeek(tif, row, sample)) != 0:
        #
        # Decompress desired row into user buffer.
        e = (*tif.tif_decoderow)
        (tif, buf, tif.tif_scanlinesize, sample)
        tif.tif_row += 1
        if e:
            (*tif.tif_postdecode)(tif, buf, tif.tif_scanlinesize)
    return (e > 0 ? 1 : -1)

#
# Read a strip of data and decompress the specified
# amount into the user-supplied buffer.
tsize_t
def TIFFReadEncodedStrip(tif, strip, buf, size):
    td = &tif.tif_dir
    nrows: "uint32" = None
    stripsize: "tsize_t" = None

    if not TIFFCheckRead(tif, 0):
        return (-1)
    if strip >= td.td_nstrips:
        TIFFError(tif.tif_name, "%ld: Strip out of range, max %ld", strip, td.td_nstrips)
        return (-1)
    #
    # Calculate the strip size according to the number of
    # rows in the strip (check for truncated last strip).
    if strip != td.td_nstrips-1 or (nrows = td.td_imagelength % td.td_rowsperstrip) == 0:
        nrows = td.td_rowsperstrip
    stripsize = TIFFVStripSize(tif, nrows)
    if size == (tsize_t) -1:
        size = stripsize
    elif size > stripsize:
        size = stripsize
    if TIFFFillStrip(tif, strip) and (*tif.tif_decodestrip)(tif, buf, size, (strip / td.td_stripsperimage)):
        (*tif.tif_postdecode)(tif, buf, size)
        return (size)
    else:
        return ((tsize_t) -1)

tsize_t: "static" = None
def TIFFReadRawStrip1(tif, strip, buf, size, module):
    td = &tif.tif_dir

    if not isMapped(tif):
        cc: "tsize_t" = None

        if not SeekOK(tif, td.td_stripoffset[strip]):
            TIFFError(module, "%s: Seek error at scanline %lu, strip %lu", tif.tif_name, tif.tif_row, strip)
            return (-1)
        cc = TIFFReadFile(tif, buf, size)
        if cc != size:
            TIFFError(module, "%s: Read error at scanline %lu; got %lu bytes, expected %lu", tif.tif_name, tif.tif_row, cc, size)
            return (-1)
    else:
        if td.td_stripoffset[strip] + size > tif.tif_size:
            TIFFError(module, "%s: Read error at scanline %lu, strip %lu; got %lu bytes, expected %lu", tif.tif_name, tif.tif_row, strip, tif.tif_size - td.td_stripoffset[strip], size)
            return (-1)
        _TIFFmemcpy(buf, tif.tif_base + td.td_stripoffset[strip], size)
    return (size)

#
# Read a strip of data from the file.
tsize_t
def TIFFReadRawStrip(tif, strip, buf, size):
    module = "TIFFReadRawStrip"
    td = &tif.tif_dir
    bytecount: "tsize_t" = None

    if not TIFFCheckRead(tif, 0):
        return ((tsize_t) -1)
    if strip >= td.td_nstrips:
        TIFFError(tif.tif_name, "%lu: Strip out of range, max %lu", strip, td.td_nstrips)
        return ((tsize_t) -1)
    bytecount = td.td_stripbytecount[strip]
    if bytecount <= 0:
        TIFFError(tif.tif_name, "%lu: Invalid strip byte count, strip %lu", bytecount, strip)
        return ((tsize_t) -1)
    if size != (tsize_t)-1 and size < bytecount:
        bytecount = size
    return (TIFFReadRawStrip1(tif, strip, buf, bytecount, module))

#
# Read the specified strip and setup for decoding.
# The data buffer is expanded, as necessary, to
# hold the strip's data.
int: "static" = None
def TIFFFillStrip(tif, strip):
    module = "TIFFFillStrip"
    td = &tif.tif_dir
    bytecount: "tsize_t" = None

    bytecount = td.td_stripbytecount[strip]
    if bytecount <= 0:
        TIFFError(tif.tif_name, "%lu: Invalid strip byte count, strip %lu", bytecount, strip)
        return (0)
    if isMapped(tif) and (isFillOrder(tif, td.td_fillorder) or (tif.tif_flags & TIFF_NOBITREV)):
        #
        # The image is mapped into memory and we either don't
        # need to flip bits or the compression routine is going
        # to handle this operation itself.  In this case, avoid
        # copying the raw data and instead just reference the
        # data from the memory mapped file image.  This assumes
        # that the decompression routines do not modify the
        # contents of the raw data buffer (if they try to,
        # the application will get a fault since the file is
        # mapped read-only).
        if (tif.tif_flags & TIFF_MYBUFFER) and tif.tif_rawdata:
            _TIFFfree(tif.tif_rawdata)
        tif.tif_flags &= ~TIFF_MYBUFFER
        if td.td_stripoffset[strip] + bytecount > tif.tif_size:
            #
            # This error message might seem strange, but it's
            # what would happen if a read were done instead.
            TIFFError(module, "%s: Read error on strip %lu; got %lu bytes, expected %lu", tif.tif_name, strip, tif.tif_size - td.td_stripoffset[strip], bytecount)
            tif.tif_curstrip = NOSTRIP
            return (0)
        tif.tif_rawdatasize = bytecount
        tif.tif_rawdata = tif.tif_base + td.td_stripoffset[strip]
    else:
        #
        # Expand raw data buffer, if needed, to
        # hold data strip coming from file
        # (perhaps should set upper bound on
        # the size of a buffer we'll use?).
        if bytecount > tif.tif_rawdatasize:
            tif.tif_curstrip = NOSTRIP
            if (tif.tif_flags & TIFF_MYBUFFER) == 0:
                TIFFError(module, "%s: Data buffer too small to hold strip %lu", tif.tif_name, strip)
                return (0)
            if not TIFFReadBufferSetup(tif, 0, TIFFroundup(bytecount, 1024)):
                return (0)
        if TIFFReadRawStrip1(tif, strip, tif.tif_rawdata, bytecount, module) != bytecount:
            return (0)
        if not isFillOrder(tif, td.td_fillorder) and (tif.tif_flags & TIFF_NOBITREV) == 0:
            TIFFReverseBits(tif.tif_rawdata, bytecount)
    return (TIFFStartStrip(tif, strip))

#
# Tile-oriented Read Support
# Contributed by Nancy Cam (Silicon Graphics).

#
# Read and decompress a tile of data.  The
# tile is selected by the (x,y,z,s) coordinates.
tsize_t
def TIFFReadTile(tif, buf, x, y, z, s):
    if not TIFFCheckRead(tif, 1) or not TIFFCheckTile(tif, x, y, z, s):
        return (-1)
    return (TIFFReadEncodedTile(tif, TIFFComputeTile(tif, x, y, z, s), buf, (tsize_t) -1))

#
# Read a tile of data and decompress the specified
# amount into the user-supplied buffer.
tsize_t
def TIFFReadEncodedTile(tif, tile, buf, size):
    td = &tif.tif_dir
    tilesize = tif.tif_tilesize

    if not TIFFCheckRead(tif, 1):
        return (-1)
    if tile >= td.td_nstrips:
        TIFFError(tif.tif_name, "%ld: Tile out of range, max %ld", tile, td.td_nstrips)
        return (-1)
    if size == (tsize_t) -1:
        size = tilesize
    elif size > tilesize:
        size = tilesize
    if TIFFFillTile(tif, tile) and (*tif.tif_decodetile)(tif, buf, size, (tile/td.td_stripsperimage)):
        (*tif.tif_postdecode)(tif, buf, size)
        return (size)
    else:
        return (-1)

tsize_t: "static" = None
def TIFFReadRawTile1(tif, tile, buf, size, module):
    td = &tif.tif_dir

    if not isMapped(tif):
        cc: "tsize_t" = None

        if not SeekOK(tif, td.td_stripoffset[tile]):
            TIFFError(module, "%s: Seek error at row %ld, col %ld, tile %ld", tif.tif_name, tif.tif_row, tif.tif_col, tile)
            return ((tsize_t) -1)
        cc = TIFFReadFile(tif, buf, size)
        if cc != size:
            TIFFError(module, "%s: Read error at row %ld, col %ld; got %lu bytes, expected %lu", tif.tif_name, tif.tif_row, tif.tif_col, cc, size)
            return ((tsize_t) -1)
    else:
        if td.td_stripoffset[tile] + size > tif.tif_size:
            TIFFError(module, "%s: Read error at row %ld, col %ld, tile %ld; got %lu bytes, expected %lu", tif.tif_name, tif.tif_row, tif.tif_col, tile, tif.tif_size - td.td_stripoffset[tile], size)
            return ((tsize_t) -1)
        _TIFFmemcpy(buf, tif.tif_base + td.td_stripoffset[tile], size)
    return (size)

#
# Read a tile of data from the file.
tsize_t
def TIFFReadRawTile(tif, tile, buf, size):
    module = "TIFFReadRawTile"
    td = &tif.tif_dir
    bytecount: "tsize_t" = None

    if not TIFFCheckRead(tif, 1):
        return ((tsize_t) -1)
    if tile >= td.td_nstrips:
        TIFFError(tif.tif_name, "%lu: Tile out of range, max %lu", tile, td.td_nstrips)
        return ((tsize_t) -1)
    bytecount = td.td_stripbytecount[tile]
    if size != (tsize_t) -1 and size < bytecount:
        bytecount = size
    return (TIFFReadRawTile1(tif, tile, buf, bytecount, module))

#
# Read the specified tile and setup for decoding.
# The data buffer is expanded, as necessary, to
# hold the tile's data.
int: "static" = None
def TIFFFillTile(tif, tile):
    module = "TIFFFillTile"
    td = &tif.tif_dir
    bytecount: "tsize_t" = None

    bytecount = td.td_stripbytecount[tile]
    if bytecount <= 0:
        TIFFError(tif.tif_name, "%lu: Invalid tile byte count, tile %lu", bytecount, tile)
        return (0)
    if isMapped(tif) and (isFillOrder(tif, td.td_fillorder) or (tif.tif_flags & TIFF_NOBITREV)):
        #
        # The image is mapped into memory and we either don't
        # need to flip bits or the compression routine is going
        # to handle this operation itself.  In this case, avoid
        # copying the raw data and instead just reference the
        # data from the memory mapped file image.  This assumes
        # that the decompression routines do not modify the
        # contents of the raw data buffer (if they try to,
        # the application will get a fault since the file is
        # mapped read-only).
        if (tif.tif_flags & TIFF_MYBUFFER) and tif.tif_rawdata:
            _TIFFfree(tif.tif_rawdata)
        tif.tif_flags &= ~TIFF_MYBUFFER
        if td.td_stripoffset[tile] + bytecount > tif.tif_size:
            tif.tif_curtile = NOTILE
            return (0)
        tif.tif_rawdatasize = bytecount
        tif.tif_rawdata = tif.tif_base + td.td_stripoffset[tile]
    else:
        #
        # Expand raw data buffer, if needed, to
        # hold data tile coming from file
        # (perhaps should set upper bound on
        # the size of a buffer we'll use?).
        if bytecount > tif.tif_rawdatasize:
            tif.tif_curtile = NOTILE
            if (tif.tif_flags & TIFF_MYBUFFER) == 0:
                TIFFError(module, "%s: Data buffer too small to hold tile %ld", tif.tif_name, tile)
                return (0)
            if not TIFFReadBufferSetup(tif, 0, TIFFroundup(bytecount, 1024)):
                return (0)
        if TIFFReadRawTile1(tif, tile, tif.tif_rawdata, bytecount, module) != bytecount:
            return (0)
        if not isFillOrder(tif, td.td_fillorder) and (tif.tif_flags & TIFF_NOBITREV) == 0:
            TIFFReverseBits(tif.tif_rawdata, bytecount)
    return (TIFFStartTile(tif, tile))

#
# Setup the raw data buffer in preparation for
# reading a strip of raw data.  If the buffer
# is specified as zero, then a buffer of appropriate
# size is allocated by the library.  Otherwise,
# the client must guarantee that the buffer is
# large enough to hold any individual strip of
# raw data.
int
def TIFFReadBufferSetup(tif, bp, size):
    module = "TIFFReadBufferSetup"

    if tif.tif_rawdata:
        if tif.tif_flags & TIFF_MYBUFFER:
            _TIFFfree(tif.tif_rawdata)
        tif.tif_rawdata = None
    if bp:
        tif.tif_rawdatasize = size
        tif.tif_rawdata = bp
        tif.tif_flags &= ~TIFF_MYBUFFER
    else:
        tif.tif_rawdatasize = TIFFroundup(size, 1024)
        tif.tif_rawdata = _TIFFmalloc(tif.tif_rawdatasize)
        tif.tif_flags |= TIFF_MYBUFFER
    if tif.tif_rawdata == None:
        TIFFError(module, "%s: No space for data buffer at scanline %ld", tif.tif_name, tif.tif_row)
        tif.tif_rawdatasize = 0
        return (0)
    return (1)

#
# Set state to appear as if a
# strip has just been read in.
int: "static" = None
def TIFFStartStrip(tif, strip):
    td = &tif.tif_dir

    if (tif.tif_flags & TIFF_CODERSETUP) == 0:
        if not (*tif.tif_setupdecode)(tif):
            return (0)
        tif.tif_flags |= TIFF_CODERSETUP
    tif.tif_curstrip = strip
    tif.tif_row = (strip % td.td_stripsperimage) * td.td_rowsperstrip
    tif.tif_rawcp = tif.tif_rawdata
    tif.tif_rawcc = td.td_stripbytecount[strip]
    return ((*tif.tif_predecode)(tif, (strip / td.td_stripsperimage)))

#
# Set state to appear as if a
# tile has just been read in.
int: "static" = None
def TIFFStartTile(tif, tile):
    td = &tif.tif_dir

    if (tif.tif_flags & TIFF_CODERSETUP) == 0:
        if not (*tif.tif_setupdecode)(tif):
            return (0)
        tif.tif_flags |= TIFF_CODERSETUP
    tif.tif_curtile = tile
    tif.tif_row =
    (tile % TIFFhowmany(td.td_imagewidth, td.td_tilewidth)) *
    td.td_tilelength
    tif.tif_col =
    (tile % TIFFhowmany(td.td_imagelength, td.td_tilelength)) *
    td.td_tilewidth
    tif.tif_rawcp = tif.tif_rawdata
    tif.tif_rawcc = td.td_stripbytecount[tile]
    return ((*tif.tif_predecode)(tif, (tile/td.td_stripsperimage)))

int: "static" = None
def TIFFCheckRead(tif, tiles):
    if tif.tif_mode == O_WRONLY:
        TIFFError(tif.tif_name, "File not open for reading")
        return (0)
    if tiles ^ isTiled(tif):
        TIFFError(tif.tif_name, tiles ? "Can not read tiles from a stripped image" : "Can not read scanlines from a tiled image")
        return (0)
    return (1)

void
_TIFFNoPostDecode(TIFF* tif, tidata_t buf, tsize_t cc)
    tif; buf; cc

void
_TIFFSwab16BitData(TIFF* tif, tidata_t buf, tsize_t cc)
    RWFUNCTION(RWSTRING("_TIFFSwab16BitData"))
    tif

    RWASSERT((cc & 1) == 0)
    TIFFSwabArrayOfShort(buf, cc/2)

    RWRETURNVOID()

void
_TIFFSwab32BitData(TIFF* tif, tidata_t buf, tsize_t cc)
    RWFUNCTION(RWSTRING("_TIFFSwab32BitData"))
    tif

    RWASSERT((cc & 3) == 0)
    TIFFSwabArrayOfLong(buf, cc/4)

    RWRETURNVOID()


void
_TIFFSwab64BitData(TIFF* tif, tidata_t buf, tsize_t cc)
    RWFUNCTION(RWSTRING("_TIFFSwab64BitData"))
    tif
    RWASSERT((cc & 7) == 0)
    TIFFSwabArrayOfDouble(buf, cc/8)

    RWRETURNVOID()
