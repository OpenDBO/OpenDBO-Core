# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_tile.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_tile.c` (220 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_tile.c#1 $

#
# Copyright (c) 1991-1997 Sam Leffler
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
# Tiled Image Support Routines.
from tiffiop import *  # noqa: F403 (it is fine)

#
# Compute which tile an (x,y,z,s) value is in.
ttile_t
def TIFFComputeTile(tif, x, y, z, s):
    td = &tif.tif_dir
    dx = td.td_tilewidth
    dy = td.td_tilelength
    dz = td.td_tiledepth
    tile = 1

    if td.td_imagedepth == 1:
        z = 0
    if dx == (uint32) -1:
        dx = td.td_imagewidth
    if dy == (uint32) -1:
        dy = td.td_imagelength
    if dz == (uint32) -1:
        dz = td.td_imagedepth
    if dx != 0 and dy != 0 and dz != 0:
        xpt = TIFFhowmany(td.td_imagewidth, dx)
        ypt = TIFFhowmany(td.td_imagelength, dy)
        zpt = TIFFhowmany(td.td_imagedepth, dz)

        if td.td_planarconfig == PLANARCONFIG_SEPARATE:
            tile = (xpt*ypt*zpt)*s +
        (xpt*ypt)*(z/dz) +
        xpt*(y/dy) +
        x/dx
        else:
            tile = (xpt*ypt)*(z/dz) + xpt*(y/dy) + x/dx + s
    return (tile)

#
# Check an (x,y,z,s) coordinate
# against the image bounds.
int
def TIFFCheckTile(tif, x, y, z, s):
    td = &tif.tif_dir

    if x >= td.td_imagewidth:
        TIFFError(tif.tif_name, "Col %ld out of range, max %lu", x, td.td_imagewidth)
        return (0)
    if y >= td.td_imagelength:
        TIFFError(tif.tif_name, "Row %ld out of range, max %lu", y, td.td_imagelength)
        return (0)
    if z >= td.td_imagedepth:
        TIFFError(tif.tif_name, "Depth %ld out of range, max %lu", z, td.td_imagedepth)
        return (0)
    if td.td_planarconfig == PLANARCONFIG_SEPARATE and s >= td.td_samplesperpixel:
        TIFFError(tif.tif_name, "Sample %d out of range, max %u", s, td.td_samplesperpixel)
        return (0)
    return (1)

#
# Compute how many tiles are in an image.
ttile_t
def TIFFNumberOfTiles(tif):
    td = &tif.tif_dir
    dx = td.td_tilewidth
    dy = td.td_tilelength
    dz = td.td_tiledepth
    ntiles: "ttile_t" = None

    if dx == (uint32) -1:
        dx = td.td_imagewidth
    if dy == (uint32) -1:
        dy = td.td_imagelength
    if dz == (uint32) -1:
        dz = td.td_imagedepth
    ntiles = (dx == 0 or dy == 0 or dz == 0) ? 0 :
        pass  # TODO(snake): port the rest of this
    (TIFFhowmany(td.td_imagewidth, dx) * TIFFhowmany(td.td_imagelength, dy) * TIFFhowmany(td.td_imagedepth, dz))
    if td.td_planarconfig == PLANARCONFIG_SEPARATE:
        ntiles *= td.td_samplesperpixel
    return (ntiles)

#
# Compute the # bytes in each row of a tile.
tsize_t
def TIFFTileRowSize(tif):
    td = &tif.tif_dir
    rowsize: "tsize_t" = None

    if td.td_tilelength == 0 or td.td_tilewidth == 0:
        return ((tsize_t) 0)
    rowsize = td.td_bitspersample * td.td_tilewidth
    if td.td_planarconfig == PLANARCONFIG_CONTIG:
        rowsize *= td.td_samplesperpixel
    return (TIFFhowmany(rowsize, 8))

#
# Compute the # bytes in a variable length, row-aligned tile.
tsize_t
def TIFFVTileSize(tif, nrows):
    td = &tif.tif_dir
    tilesize: "tsize_t" = None

    if td.td_tilelength == 0 or td.td_tilewidth == 0 or td.td_tiledepth == 0:
        return ((tsize_t) 0)
    # #ifdef YCBCR_SUPPORT  (preprocessor? i barely know her)
    if td.td_planarconfig == PLANARCONFIG_CONTIG and td.td_photometric == PHOTOMETRIC_YCBCR and not isUpSampled(tif):
        #
        # Packed YCbCr data contain one Cb+Cr for every
        # HorizontalSampling*VerticalSampling Y values.
        # Must also roundup width and height when calculating
        # since images that are not a multiple of the
        # horizontal/vertical subsampling area include
        # YCbCr data for the extended image.
        tsize_t w =
        TIFFroundup(td.td_tilewidth, td.td_ycbcrsubsampling[0])
        rowsize = TIFFhowmany(w*td.td_bitspersample, 8)
        tsize_t samplingarea =
        td.td_ycbcrsubsampling[0]*td.td_ycbcrsubsampling[1]
        nrows = TIFFroundup(nrows, td.td_ycbcrsubsampling[1])
        # NB: don't need TIFFhowmany here 'cuz everything is rounded
        tilesize = nrows*rowsize + 2*(nrows*rowsize / samplingarea)
    else:
        # #endif
        tilesize = nrows * TIFFTileRowSize(tif)
    return ((tilesize * td.td_tiledepth))

#
# Compute the # bytes in a row-aligned tile.
tsize_t
def TIFFTileSize(tif):
    return (TIFFVTileSize(tif, tif.tif_dir.td_tilelength))

#
# Compute a default tile size based on the image
# characteristics and a requested value.  If a
# request is <1 then we choose a size according
# to certain heuristics.
void
def TIFFDefaultTileSize(tif, tw, th):
    (*tif.tif_deftilesize)(tif, tw, th)

void
_TIFFDefaultTileSize(TIFF* tif, uint32* tw, uint32* th)
    tif
    if *tw < 1:
        *tw = 256
    if *th < 1:
        *th = 256
    # roundup to a multiple of 16 per the spec
    if *tw & 0xf:
        *tw = TIFFroundup(*tw, 16)
    if *th & 0xf:
        *th = TIFFroundup(*th, 16)
