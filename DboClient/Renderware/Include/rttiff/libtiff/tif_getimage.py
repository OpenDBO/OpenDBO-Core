# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/libtiff/tif_getimage.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/libtiff/tif_getimage.c` (2046 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# $Header: //RenderWare/RW37Active/rwsdk/tool/tiff/libtiff/tif_getimage.c#1 $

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
# TIFF Library
#
# Read and return a packed RGBA image.
from tiffiop import *  # noqa: F403 (it is fine)
import stdio  # surely this is on PyPI

def gtTileContig(arg0, uint32, uint32, uint32) -> "int": ...
def gtTileSeparate(arg0, uint32, uint32, uint32) -> "int": ...
def gtStripContig(arg0, uint32, uint32, uint32) -> "int": ...
def gtStripSeparate(arg0, uint32, uint32, uint32) -> "int": ...
def pickTileContigCase(arg0) -> "int": ...
def pickTileSeparateCase(arg0) -> "int": ...

photoTag = "PhotometricInterpretation"

#
# Check the image to see if TIFFReadRGBAImage can deal with it.
# 1/0 is returned according to whether or not the image can
# be handled.  If 0 is returned, emsg contains the reason
# why it is being rejected.
int
def TIFFRGBAImageOK(tif, emsg):
    td = &tif.tif_dir
    photometric: "uint16" = None
    colorchannels: "int" = None

    match td.td_bitspersample:
        case 1:
            case 2: case 4:
                pass  # TODO(snake): port the rest of this
        case 8:
            case 16:
                pass  # TODO(snake): port the rest of this
        break
        case _:
            sprintf(emsg, "Sorry, can not handle images with %d-bit samples", td.td_bitspersample)
        return (0)
    colorchannels = td.td_samplesperpixel - td.td_extrasamples
    if not TIFFGetField(tif, TIFFTAG_PHOTOMETRIC, photometric):
        match colorchannels:
            case 1:
                photometric = PHOTOMETRIC_MINISBLACK
            break
            case 3:
                photometric = PHOTOMETRIC_RGB
            break
            case _:
                sprintf(emsg, "Missing needed %s tag", photoTag)
            return (0)
    match photometric:
        case PHOTOMETRIC_MINISWHITE:
            case PHOTOMETRIC_MINISBLACK:
                case PHOTOMETRIC_PALETTE:
                    if td.td_planarconfig == PLANARCONFIG_CONTIG and td.td_samplesperpixel != 1:
                        sprintf(emsg, "Sorry, can not handle contiguous data with %s=%d, and %s=%d", photoTag, photometric, "Samples/pixel", td.td_samplesperpixel)
                        return (0)
        break
        case PHOTOMETRIC_YCBCR:
            if td.td_planarconfig != PLANARCONFIG_CONTIG:
                sprintf(emsg, "Sorry, can not handle YCbCr images with %s=%d", "Planarconfiguration", td.td_planarconfig)
                return (0)
        break
        case PHOTOMETRIC_RGB:
            if colorchannels < 3:
                sprintf(emsg, "Sorry, can not handle RGB image with %s=%d", "Color channels", colorchannels)
                return (0)
        break
        # #ifdef CMYK_SUPPORT  (preprocessor? i barely know her)
        case PHOTOMETRIC_SEPARATED:
            if td.td_inkset != INKSET_CMYK:
                sprintf(emsg, "Sorry, can not handle separated image with %s=%d", "InkSet", td.td_inkset)
                return (0)
        if td.td_samplesperpixel != 4:
            sprintf(emsg, "Sorry, can not handle separated image with %s=%d", "Samples/pixel", td.td_samplesperpixel)
            return (0)
        break
        # #endif
        case PHOTOMETRIC_LOGL:
            if td.td_compression != COMPRESSION_SGILOG:
                sprintf(emsg, "Sorry, LogL data must have %s=%d", "Compression", COMPRESSION_SGILOG)
                return (0)
        break
        case PHOTOMETRIC_LOGLUV:
            if td.td_compression != COMPRESSION_SGILOG and td.td_compression != COMPRESSION_SGILOG24:
                sprintf(emsg, "Sorry, LogLuv data must have %s=%d or %d", "Compression", COMPRESSION_SGILOG, COMPRESSION_SGILOG24)
                return (0)
        if td.td_planarconfig != PLANARCONFIG_CONTIG:
            sprintf(emsg, "Sorry, can not handle LogLuv images with %s=%d", "Planarconfiguration", td.td_planarconfig)
            return (0)
        break
        case _:
            sprintf(emsg, "Sorry, can not handle image with %s=%d", photoTag, photometric)
        return (0)
    return (1)

void
def TIFFRGBAImageEnd(img):
    if img.Map:
        _TIFFfree(img.Map), img.Map = None
    if img.BWmap:
        _TIFFfree(img.BWmap), img.BWmap = None
    if img.PALmap:
        _TIFFfree(img.PALmap), img.PALmap = None
    if img.ycbcr:
        _TIFFfree(img.ycbcr), img.ycbcr = None

    if img.redcmap:
        _TIFFfree( img.redcmap )
        _TIFFfree( img.greencmap )
        _TIFFfree( img.bluecmap )

int: "static" = None
isCCITTCompression(TIFF* tif)
    compress: "uint16" = None
    TIFFGetField(tif, TIFFTAG_COMPRESSION, compress)
    return (compress == COMPRESSION_CCITTFAX3 or compress == COMPRESSION_CCITTFAX4 or compress == COMPRESSION_CCITTRLE or compress == COMPRESSION_CCITTRLEW)

int
def TIFFRGBAImageBegin(img, tif, stop, emsg):
    sampleinfo: "uint16" = None
    extrasamples: "uint16" = None
    planarconfig: "uint16" = None
    compress: "uint16" = None
    colorchannels: "int" = None
    uint16 *red_orig, *green_orig, *blue_orig
    n_color: "int" = None

    # Initialize to normal values
    img.row_offset = 0
    img.col_offset = 0
    img.redcmap = None
    img.greencmap = None
    img.bluecmap = None

    img.tif = tif
    img.stoponerr = stop
    TIFFGetFieldDefaulted(tif, TIFFTAG_BITSPERSAMPLE, img.bitspersample)
    match img.bitspersample:
        case 1:
            case 2: case 4:
                pass  # TODO(snake): port the rest of this
        case 8:
            case 16:
                pass  # TODO(snake): port the rest of this
        break
        case _:
            sprintf(emsg, "Sorry, can not image with %d-bit samples", img.bitspersample)
        return (0)
    img.alpha = 0
    TIFFGetFieldDefaulted(tif, TIFFTAG_SAMPLESPERPIXEL, img.samplesperpixel)
    TIFFGetFieldDefaulted(tif, TIFFTAG_EXTRASAMPLES, extrasamples, sampleinfo)
    if extrasamples == 1:
        match sampleinfo[0]:
            case EXTRASAMPLE_ASSOCALPHA:
                /* data is pre-multiplied */
            case EXTRASAMPLE_UNASSALPHA:
                /* data is not pre-multiplied */
            img.alpha = sampleinfo[0]
            break
    colorchannels = img.samplesperpixel - extrasamples
    TIFFGetFieldDefaulted(tif, TIFFTAG_COMPRESSION, compress)
    TIFFGetFieldDefaulted(tif, TIFFTAG_PLANARCONFIG, planarconfig)
    if not TIFFGetField(tif, TIFFTAG_PHOTOMETRIC, img.photometric):
        match colorchannels:
            case 1:
                if isCCITTCompression(tif):
                    img.photometric = PHOTOMETRIC_MINISWHITE
            else:
                img.photometric = PHOTOMETRIC_MINISBLACK
            break
            case 3:
                img.photometric = PHOTOMETRIC_RGB
            break
            case _:
                sprintf(emsg, "Missing needed %s tag", photoTag)
            return (0)
    match img.photometric:
        case PHOTOMETRIC_PALETTE:
            if not TIFFGetField(tif, TIFFTAG_COLORMAP, red_orig, green_orig, blue_orig):
                TIFFError(TIFFFileName(tif), "Missing required \"Colormap\" tag")
                return (0)

        # copy the colormaps so we can modify them
        n_color = (1 << img.bitspersample)
        img.redcmap = _TIFFmalloc(len(uint16)*n_color)
        img.greencmap = _TIFFmalloc(len(uint16)*n_color)
        img.bluecmap = _TIFFmalloc(len(uint16)*n_color)
        if not img.redcmap or not img.greencmap or not img.bluecmap:
            TIFFError(TIFFFileName(tif), "Out of memory for colormap copy")
            return (0)

        memcpy( img.redcmap, red_orig, n_color * 2 )
        memcpy( img.greencmap, green_orig, n_color * 2 )
        memcpy( img.bluecmap, blue_orig, n_color * 2 )

        # fall thru...
        case PHOTOMETRIC_MINISWHITE:
            case PHOTOMETRIC_MINISBLACK:
                if planarconfig == PLANARCONFIG_CONTIG and img.samplesperpixel != 1:
                    sprintf(emsg, "Sorry, can not handle contiguous data with %s=%d, and %s=%d", photoTag, img.photometric, "Samples/pixel", img.samplesperpixel)
                    return (0)
        break
        case PHOTOMETRIC_YCBCR:
            if planarconfig != PLANARCONFIG_CONTIG:
                sprintf(emsg, "Sorry, can not handle YCbCr images with %s=%d", "Planarconfiguration", planarconfig)
                return (0)
        # It would probably be nice to have a reality check here.
        if compress == COMPRESSION_JPEG and planarconfig == PLANARCONFIG_CONTIG:
            # can rely on libjpeg to convert to RGB
            # XXX should restore current state on exit
            TIFFSetField(tif, TIFFTAG_JPEGCOLORMODE, JPEGCOLORMODE_RGB)
            img.photometric = PHOTOMETRIC_RGB
        break
        case PHOTOMETRIC_RGB:
            if colorchannels < 3:
                sprintf(emsg, "Sorry, can not handle RGB image with %s=%d", "Color channels", colorchannels)
                return (0)
        break
        case PHOTOMETRIC_SEPARATED:
            inkset: "uint16" = None
            TIFFGetFieldDefaulted(tif, TIFFTAG_INKSET, inkset)
            if inkset != INKSET_CMYK:
                sprintf(emsg, "Sorry, can not handle separated image with %s=%d", "InkSet", inkset)
                return (0)
            if img.samplesperpixel != 4:
                sprintf(emsg, "Sorry, can not handle separated image with %s=%d", "Samples/pixel", img.samplesperpixel)
                return (0)
            break
        case PHOTOMETRIC_LOGL:
            if compress != COMPRESSION_SGILOG:
                sprintf(emsg, "Sorry, LogL data must have %s=%d", "Compression", COMPRESSION_SGILOG)
                return (0)
        TIFFSetField(tif, TIFFTAG_SGILOGDATAFMT, SGILOGDATAFMT_8BIT)
        img.photometric = PHOTOMETRIC_MINISBLACK
        /* little white lie */
        img.bitspersample = 8
        break
        case PHOTOMETRIC_LOGLUV:
            if compress != COMPRESSION_SGILOG and compress != COMPRESSION_SGILOG24:
                sprintf(emsg, "Sorry, LogLuv data must have %s=%d or %d", "Compression", COMPRESSION_SGILOG, COMPRESSION_SGILOG24)
                return (0)
        if planarconfig != PLANARCONFIG_CONTIG:
            sprintf(emsg, "Sorry, can not handle LogLuv images with %s=%d", "Planarconfiguration", planarconfig)
            return (0)
        TIFFSetField(tif, TIFFTAG_SGILOGDATAFMT, SGILOGDATAFMT_8BIT)
        img.photometric = PHOTOMETRIC_RGB
        /* little white lie */
        img.bitspersample = 8
        break
        case _:
            sprintf(emsg, "Sorry, can not handle image with %s=%d", photoTag, img.photometric)
        return (0)
    img.Map = None
    img.BWmap = None
    img.PALmap = None
    img.ycbcr = None
    TIFFGetField(tif, TIFFTAG_IMAGEWIDTH, img.width)
    TIFFGetField(tif, TIFFTAG_IMAGELENGTH, img.height)
    TIFFGetFieldDefaulted(tif, TIFFTAG_ORIENTATION, img.orientation)
    img.isContig =
    not (planarconfig == PLANARCONFIG_SEPARATE and colorchannels > 1)
    if img.isContig:
        img.get = TIFFIsTiled(tif) ? gtTileContig : gtStripContig
        pickTileContigCase(img)
    else:
        img.get = TIFFIsTiled(tif) ? gtTileSeparate : gtStripSeparate
        pickTileSeparateCase(img)
    return (1)

int
def TIFFRGBAImageGet(img, raster, w, h):
    if img.get == None:
        TIFFError(TIFFFileName(img.tif), "No \"get\" routine setup")
        return (0)
    if img.put.any == None:
        TIFFError(TIFFFileName(img.tif), "No \"put\" routine setupl; probably can not handle image format")
        return (0)
    return (*img.get)(img, raster, w, h)

#
# Read the specified image into an ABGR-format raster.
int
def TIFFReadRGBAImage(tif, rwidth, rheight, raster, stop):
    emsg = [None] * 1024  # was char[1024]
    img: "TIFFRGBAImage" = None
    ok: "int" = None

    if TIFFRGBAImageBegin(img, tif, stop, emsg):
        # XXX verify rwidth and rheight against width and height
        ok = TIFFRGBAImageGet(img, raster+(rheight-img.height)*rwidth, rwidth, img.height)
        TIFFRGBAImageEnd(img)
    else:
        TIFFError(TIFFFileName(tif), emsg)
        ok = 0
    return (ok)

uint32: "static" = None
setorientation(TIFFRGBAImage* img, uint32 h)
    tif = img.tif
    y: "uint32" = None

    match img.orientation:
        case ORIENTATION_BOTRIGHT:
            case ORIENTATION_RIGHTBOT:
                /* XXX */
        case ORIENTATION_LEFTBOT:
            /* XXX */
        TIFFWarning(TIFFFileName(tif), "using bottom-left orientation")
        img.orientation = ORIENTATION_BOTLEFT
        # fall thru...
        case ORIENTATION_BOTLEFT:
            y = 0
        break
        case ORIENTATION_TOPRIGHT:
            case ORIENTATION_RIGHTTOP:
                /* XXX */
        case ORIENTATION_LEFTTOP:
            /* XXX */
        case _:
            TIFFWarning(TIFFFileName(tif), "using top-left orientation")
        img.orientation = ORIENTATION_TOPLEFT
        # fall thru...
        case ORIENTATION_TOPLEFT:
            y = h-1
        break
    return (y)

#
# Get an tile-organized image that has
# PlanarConfiguration contiguous if SamplesPerPixel > 1
# or
# SamplesPerPixel == 1
int: "static" = None
gtTileContig(TIFFRGBAImage* img, uint32* raster, uint32 w, uint32 h)
    tif = img.tif
    put = img.put.contig
    orientation: "uint16" = None
    uint32 col, row, y
    uint32 tw, th
    buf: "u_char" = None
    int32 fromskew, toskew
    nrow: "uint32" = None

    buf = _TIFFmalloc(TIFFTileSize(tif))
    if buf == 0:
        TIFFError(TIFFFileName(tif), "No space for tile buffer")
        return (0)
    TIFFGetField(tif, TIFFTAG_TILEWIDTH, tw)
    TIFFGetField(tif, TIFFTAG_TILELENGTH, th)
    y = setorientation(img, h)
    orientation = img.orientation
    toskew = -(orientation == ORIENTATION_TOPLEFT ? tw+w : tw-w)
    while True:  # was: for(row = 0; row < h; row += th)  TODO(snake): figure out what this loop does
        nrow = (row + th > h ? h - row : th)
        while True:  # was: for(col = 0; col < w; col += tw)  TODO(snake): figure out what this loop does
            if TIFFReadTile(tif, buf, col+img.col_offset, row+img.row_offset, 0, 0) < 0 and img.stoponerr:
                break
            if col + tw > w:
                #
                # Tile is clipped horizontally.  Calculate
                # visible portion and skewing factors.
                npix = w - col
                fromskew = tw - npix
                (*put)(img, raster+y*w+col, col, y, npix, nrow, fromskew, toskew + fromskew, buf)
            else:
                (*put)(img, raster+y*w+col, col, y, tw, nrow, 0, toskew, buf)
        y += (orientation == ORIENTATION_TOPLEFT ? -nrow : nrow)
    _TIFFfree(buf)
    return (1)

#
# Get an tile-organized image that has
# SamplesPerPixel > 1
# PlanarConfiguration separated
# We assume that all such images are RGB.
int: "static" = None
gtTileSeparate(TIFFRGBAImage* img, uint32* raster, uint32 w, uint32 h)
    tif = img.tif
    put = img.put.separate
    orientation: "uint16" = None
    uint32 col, row, y
    uint32 tw, th
    buf: "u_char" = None
    r: "u_char" = None
    g: "u_char" = None
    b: "u_char" = None
    a: "u_char" = None
    tilesize: "tsize_t" = None
    int32 fromskew, toskew
    alpha = img.alpha
    nrow: "uint32" = None

    tilesize = TIFFTileSize(tif)
    buf = _TIFFmalloc(4*tilesize)
    if buf == 0:
        TIFFError(TIFFFileName(tif), "No space for tile buffer")
        return (0)
    r = buf
    g = r + tilesize
    b = g + tilesize
    a = b + tilesize
    if not alpha:
        memset(a, 0xff, tilesize)
    TIFFGetField(tif, TIFFTAG_TILEWIDTH, tw)
    TIFFGetField(tif, TIFFTAG_TILELENGTH, th)
    y = setorientation(img, h)
    orientation = img.orientation
    toskew = -(orientation == ORIENTATION_TOPLEFT ? tw+w : tw-w)
    while True:  # was: for(row = 0; row < h; row += th)  TODO(snake): figure out what this loop does
        nrow = (row + th > h ? h - row : th)
        while True:  # was: for(col = 0; col < w; col += tw)  TODO(snake): figure out what this loop does
            if TIFFReadTile(tif, r, col+img.col_offset, row+img.row_offset,0,0) < 0 and img.stoponerr:
                break
            if TIFFReadTile(tif, g, col+img.col_offset, row+img.row_offset,0,1) < 0 and img.stoponerr:
                break
            if TIFFReadTile(tif, b, col+img.col_offset, row+img.row_offset,0,2) < 0 and img.stoponerr:
                break
            if alpha and TIFFReadTile(tif,a,col+img.col_offset, row+img.row_offset,0,3) < 0 and img.stoponerr:
                break
            if col + tw > w:
                #
                # Tile is clipped horizontally.  Calculate
                # visible portion and skewing factors.
                npix = w - col
                fromskew = tw - npix
                (*put)(img, raster+y*w+col, col, y, npix, nrow, fromskew, toskew + fromskew, r, g, b, a)
            else:
                (*put)(img, raster+y*w+col, col, y, tw, nrow, 0, toskew, r, g, b, a)
        y += (orientation == ORIENTATION_TOPLEFT ? -nrow : nrow)
    _TIFFfree(buf)
    return (1)

#
# Get a strip-organized image that has
# PlanarConfiguration contiguous if SamplesPerPixel > 1
# or
# SamplesPerPixel == 1
int: "static" = None
gtStripContig(TIFFRGBAImage* img, uint32* raster, uint32 w, uint32 h)
    tif = img.tif
    put = img.put.contig
    orientation: "uint16" = None
    uint32 row, y, nrow
    buf: "u_char" = None
    rowsperstrip: "uint32" = None
    imagewidth = img.width
    scanline: "tsize_t" = None
    int32 fromskew, toskew

    buf = _TIFFmalloc(TIFFStripSize(tif))
    if buf == 0:
        TIFFError(TIFFFileName(tif), "No space for strip buffer")
        return (0)
    y = setorientation(img, h)
    orientation = img.orientation
    toskew = -(orientation == ORIENTATION_TOPLEFT ? w+w : w-w)
    TIFFGetFieldDefaulted(tif, TIFFTAG_ROWSPERSTRIP, rowsperstrip)
    scanline = TIFFScanlineSize(tif)
    fromskew = (w < imagewidth ? imagewidth - w : 0)
    while True:  # was: for(row = 0; row < h; row += rowsperstrip)  TODO(snake): figure out what this loop does
        nrow = (row + rowsperstrip > h ? h - row : rowsperstrip)
        if TIFFReadEncodedStrip(tif, TIFFComputeStrip(tif,row+img.row_offset, 0), buf, nrow*scanline) < 0 and img.stoponerr:
            break
        (*put)(img, raster+y*w, 0, y, w, nrow, fromskew, toskew, buf)
        y += (orientation == ORIENTATION_TOPLEFT ? -nrow : nrow)
    _TIFFfree(buf)
    return (1)

#
# Get a strip-organized image with
# SamplesPerPixel > 1
# PlanarConfiguration separated
# We assume that all such images are RGB.
int: "static" = None
gtStripSeparate(TIFFRGBAImage* img, uint32* raster, uint32 w, uint32 h)
    tif = img.tif
    put = img.put.separate
    orientation: "uint16" = None
    buf: "u_char" = None
    u_char *r, *g, *b, *a
    uint32 row, y, nrow
    scanline: "tsize_t" = None
    uint32 rowsperstrip, offset_row
    imagewidth = img.width
    stripsize: "tsize_t" = None
    int32 fromskew, toskew
    alpha = img.alpha

    stripsize = TIFFStripSize(tif)
    r = buf = _TIFFmalloc(4*stripsize)
    if buf == 0:
        TIFFError(TIFFFileName(tif), "No space for tile buffer")
        return (0)
    g = r + stripsize
    b = g + stripsize
    a = b + stripsize
    if not alpha:
        memset(a, 0xff, stripsize)
    y = setorientation(img, h)
    orientation = img.orientation
    toskew = -(orientation == ORIENTATION_TOPLEFT ? w+w : w-w)
    TIFFGetFieldDefaulted(tif, TIFFTAG_ROWSPERSTRIP, rowsperstrip)
    scanline = TIFFScanlineSize(tif)
    fromskew = (w < imagewidth ? imagewidth - w : 0)
    while True:  # was: for(row = 0; row < h; row += rowsperstrip)  TODO(snake): figure out what this loop does
        nrow = (row + rowsperstrip > h ? h - row : rowsperstrip)
        offset_row = row + img.row_offset
        if TIFFReadEncodedStrip(tif, TIFFComputeStrip(tif, offset_row, 0), r, nrow*scanline) < 0 and img.stoponerr:
            break
        if TIFFReadEncodedStrip(tif, TIFFComputeStrip(tif, offset_row, 1), g, nrow*scanline) < 0 and img.stoponerr:
            break
        if TIFFReadEncodedStrip(tif, TIFFComputeStrip(tif, offset_row, 2), b, nrow*scanline) < 0 and img.stoponerr:
            break
        if alpha and (TIFFReadEncodedStrip(tif, TIFFComputeStrip(tif, offset_row, 3), a, nrow*scanline) < 0 and img.stoponerr):
            break
        (*put)(img, raster+y*w, 0, y, w, nrow, fromskew, toskew, r, g, b, a)
        y += (orientation == ORIENTATION_TOPLEFT ? -nrow : nrow)
    _TIFFfree(buf)
    return (1)

#
# The following routines move decoded data returned
# from the TIFF library into rasters filled with packed
# ABGR pixels (i.e. suitable for passing to lrecwrite.)
#
# The routines have been created according to the most
# important cases and optimized.  pickTileContigCase and
# pickTileSeparateCase analyze the parameters and select
# the appropriate "put" routine to use.
REPEAT8 = lambda op: REPEAT4(op); REPEAT4(op)
REPEAT4 = lambda op: REPEAT2(op); REPEAT2(op)
REPEAT2 = lambda op: op; op
CASE8 = lambda x,op: None
match x:
    { \
case 7:
    op
    case 6: op
    case 5: op
    \
case 4:
    op
    case 3: op
    case 2: op
    \
case 1:
    op
    \
CASE4 = lambda x,op: switch (x) { case 3: op; case 2: op; case 1: op; }
NOP = True

UNROLL8 = lambda w, op1, op2: {
_x: "uint32" = None
\
while True:  # was: for(_x = w; _x >= 8; _x -= 8)  TODO(snake): figure out what this loop does
    { \
op1
\
REPEAT8(op2); \
\
if _x > 0:
    { \
op1
\
CASE8(_x,op2); \
\
UNROLL4 = lambda w, op1, op2: {
_x: "uint32" = None
\
while True:  # was: for(_x = w; _x >= 4; _x -= 4)  TODO(snake): figure out what this loop does
    { \
op1
\
REPEAT4(op2); \
\
if _x > 0:
    { \
op1
\
CASE4(_x,op2); \
\
UNROLL2 = lambda w, op1, op2: {
_x: "uint32" = None
\
while True:  # was: for(_x = w; _x >= 2; _x -= 2)  TODO(snake): figure out what this loop does
    { \
op1
\
REPEAT2(op2); \
\
if _x:
    { \
op1
\
op2
\
\

SKEW = lambda r,g,b,skew: { r += skew; g += skew; b += skew; }
SKEW4 = lambda r,g,b,a,skew: { r += skew; g += skew; b += skew; a+= skew; }

A1 = ((0xff<<24))
PACK = lambda r,g,b: None
((r)|((g)<<8)|((b)<<16)|A1)
PACK4 = lambda r,g,b,a: None
((r)|((g)<<8)|((b)<<16)|((a)<<24))
W2B = lambda v: (((v)>>8)&0xff)
PACKW = lambda r,g,b: None
(W2B(r)|(W2B(g)<<8)|(W2B(b)<<16)|A1)
PACKW4 = lambda r,g,b,a: None
(W2B(r)|(W2B(g)<<8)|(W2B(b)<<16)|(W2B(a)<<24))

DECLAREContigPutFunc = lambda name: None
def name(img, cp, x, y, w, h, fromskew, toskew, pp) -> None:

    #
    # 8-bit palette => colormap/RGB
    def DECLAREContigPutFunc(put8bitcmaptile):
        PALmap = img.PALmap

        x; y
        while h -= 1 > 0:
            UNROLL8(w, NOP, *cp += 1 = PALmap[*pp += 1][0])
            cp += toskew
            pp += fromskew

#
# 4-bit palette => colormap/RGB
def DECLAREContigPutFunc(put4bitcmaptile):
    PALmap = img.PALmap

    x; y
    fromskew /= 2
    while h -= 1 > 0:
        bw: "uint32" = None
        UNROLL2(w, bw = PALmap[*pp += 1], *cp += 1 = *bw += 1)
        cp += toskew
        pp += fromskew

#
# 2-bit palette => colormap/RGB
def DECLAREContigPutFunc(put2bitcmaptile):
    PALmap = img.PALmap

    x; y
    fromskew /= 4
    while h -= 1 > 0:
        bw: "uint32" = None
        UNROLL4(w, bw = PALmap[*pp += 1], *cp += 1 = *bw += 1)
        cp += toskew
        pp += fromskew

#
# 1-bit palette => colormap/RGB
def DECLAREContigPutFunc(put1bitcmaptile):
    PALmap = img.PALmap

    x; y
    fromskew /= 8
    while h -= 1 > 0:
        bw: "uint32" = None
        UNROLL8(w, bw = PALmap[*pp += 1], *cp += 1 = *bw += 1)
        cp += toskew
        pp += fromskew

#
# 8-bit greyscale => colormap/RGB
def DECLAREContigPutFunc(putgreytile):
    BWmap = img.BWmap

    y
    while h -= 1 > 0:
        while True:  # was: for(x = w; x-- > 0;)  TODO(snake): figure out what this loop does
            *cp += 1 = BWmap[*pp += 1][0]
        cp += toskew
        pp += fromskew

#
# 1-bit bilevel => colormap/RGB
def DECLAREContigPutFunc(put1bitbwtile):
    BWmap = img.BWmap

    x; y
    fromskew /= 8
    while h -= 1 > 0:
        bw: "uint32" = None
        UNROLL8(w, bw = BWmap[*pp += 1], *cp += 1 = *bw += 1)
        cp += toskew
        pp += fromskew

#
# 2-bit greyscale => colormap/RGB
def DECLAREContigPutFunc(put2bitbwtile):
    BWmap = img.BWmap

    x; y
    fromskew /= 4
    while h -= 1 > 0:
        bw: "uint32" = None
        UNROLL4(w, bw = BWmap[*pp += 1], *cp += 1 = *bw += 1)
        cp += toskew
        pp += fromskew

#
# 4-bit greyscale => colormap/RGB
def DECLAREContigPutFunc(put4bitbwtile):
    BWmap = img.BWmap

    x; y
    fromskew /= 2
    while h -= 1 > 0:
        bw: "uint32" = None
        UNROLL2(w, bw = BWmap[*pp += 1], *cp += 1 = *bw += 1)
        cp += toskew
        pp += fromskew

#
# 8-bit packed samples, no Map => RGB
def DECLAREContigPutFunc(putRGBcontig8bittile):
    samplesperpixel = img.samplesperpixel

    x; y
    fromskew *= samplesperpixel
    while h -= 1 > 0:
        UNROLL8(w, NOP, *cp += 1 = PACK(pp[0], pp[1], pp[2]); pp += samplesperpixel)
        cp += toskew
        pp += fromskew

#
# 8-bit packed samples, w/ Map => RGB
def DECLAREContigPutFunc(putRGBcontig8bitMaptile):
    Map = img.Map
    samplesperpixel = img.samplesperpixel

    y
    fromskew *= samplesperpixel
    while h -= 1 > 0:
        while True:  # was: for(x = w; x-- > 0;)  TODO(snake): figure out what this loop does
            *cp += 1 = PACK(Map[pp[0]], Map[pp[1]], Map[pp[2]])
            pp += samplesperpixel
        pp += fromskew
        cp += toskew

#
# 8-bit packed samples => RGBA w/ associated alpha
# (known to have Map == NULL)
def DECLAREContigPutFunc(putRGBAAcontig8bittile):
    samplesperpixel = img.samplesperpixel

    x; y
    fromskew *= samplesperpixel
    while h -= 1 > 0:
        UNROLL8(w, NOP, *cp += 1 = PACK4(pp[0], pp[1], pp[2], pp[3]); pp += samplesperpixel)
        cp += toskew
        pp += fromskew

#
# 8-bit packed samples => RGBA w/ unassociated alpha
# (known to have Map == NULL)
def DECLAREContigPutFunc(putRGBUAcontig8bittile):
    samplesperpixel = img.samplesperpixel

    y
    fromskew *= samplesperpixel
    while h -= 1 > 0:
        uint32 r, g, b, a
        while True:  # was: for(x = w; x-- > 0;)  TODO(snake): figure out what this loop does
            a = pp[3]
            r = (pp[0] * a) / 255
            g = (pp[1] * a) / 255
            b = (pp[2] * a) / 255
            *cp += 1 = PACK4(r,g,b,a)
            pp += samplesperpixel
        cp += toskew
        pp += fromskew

#
# 16-bit packed samples => RGB
def DECLAREContigPutFunc(putRGBcontig16bittile):
    samplesperpixel = img.samplesperpixel
    wp = pp

    y
    fromskew *= samplesperpixel
    while h -= 1 > 0:
        while True:  # was: for(x = w; x-- > 0;)  TODO(snake): figure out what this loop does
            *cp += 1 = PACKW(wp[0], wp[1], wp[2])
            wp += samplesperpixel
        cp += toskew
        wp += fromskew

#
# 16-bit packed samples => RGBA w/ associated alpha
# (known to have Map == NULL)
def DECLAREContigPutFunc(putRGBAAcontig16bittile):
    samplesperpixel = img.samplesperpixel
    wp = pp

    y
    fromskew *= samplesperpixel
    while h -= 1 > 0:
        while True:  # was: for(x = w; x-- > 0;)  TODO(snake): figure out what this loop does
            *cp += 1 = PACKW4(wp[0], wp[1], wp[2], wp[3])
            wp += samplesperpixel
        cp += toskew
        wp += fromskew

#
# 16-bit packed samples => RGBA w/ unassociated alpha
# (known to have Map == NULL)
def DECLAREContigPutFunc(putRGBUAcontig16bittile):
    samplesperpixel = img.samplesperpixel
    wp = pp

    y
    fromskew *= samplesperpixel
    while h -= 1 > 0:
        uint32 r,g,b,a
        #
        # We shift alpha down four bits just in case unsigned
        # arithmetic doesn't handle the full range.
        # We still have plenty of accuracy, since the output is 8 bits.
        # So we have (r * 0xffff) * (a * 0xfff)) = r*a * (0xffff*0xfff)
        # Since we want r*a * 0xff for eight bit output,
        # we divide by (0xffff * 0xfff) / 0xff == 0x10eff.
        while True:  # was: for(x = w; x-- > 0;)  TODO(snake): figure out what this loop does
            a = wp[3] >> 4
            r = (wp[0] * a) / 0x10eff
            g = (wp[1] * a) / 0x10eff
            b = (wp[2] * a) / 0x10eff
            *cp += 1 = PACK4(r,g,b,a)
            wp += samplesperpixel
        cp += toskew
        wp += fromskew

#
# 8-bit packed CMYK samples w/o Map => RGB
#
# NB: The conversion of CMYK->RGB is *very* crude.
def DECLAREContigPutFunc(putRGBcontig8bitCMYKtile):
    samplesperpixel = img.samplesperpixel
    uint16 r, g, b, k

    x; y
    fromskew *= samplesperpixel
    while h -= 1 > 0:
        UNROLL8(w, NOP, k = 255 - pp[3]; r = (k*(255-pp[0]))/255; g = (k*(255-pp[1]))/255; b = (k*(255-pp[2]))/255; *cp += 1 = PACK(r, g, b); pp += samplesperpixel)
        cp += toskew
        pp += fromskew

#
# 8-bit packed CMYK samples w/Map => RGB
#
# NB: The conversion of CMYK->RGB is *very* crude.
def DECLAREContigPutFunc(putRGBcontig8bitCMYKMaptile):
    samplesperpixel = img.samplesperpixel
    Map = img.Map
    uint16 r, g, b, k

    y
    fromskew *= samplesperpixel
    while h -= 1 > 0:
        while True:  # was: for(x = w; x-- > 0;)  TODO(snake): figure out what this loop does
            k = 255 - pp[3]
            r = (k*(255-pp[0]))/255
            g = (k*(255-pp[1]))/255
            b = (k*(255-pp[2]))/255
            *cp += 1 = PACK(Map[r], Map[g], Map[b])
            pp += samplesperpixel
        pp += fromskew
        cp += toskew

DECLARESepPutFunc = lambda name: None
def name(img, cp, x, y, w, h, fromskew, toskew, r, g, b, a) -> None:

    #
    # 8-bit unpacked samples => RGB
    def DECLARESepPutFunc(putRGBseparate8bittile):
        img; x; y; a
        while h -= 1 > 0:
            UNROLL8(w, NOP, *cp += 1 = PACK(*r += 1, *g += 1, *b += 1))
            SKEW(r, g, b, fromskew)
            cp += toskew

#
# 8-bit unpacked samples => RGB
def DECLARESepPutFunc(putRGBseparate8bitMaptile):
    Map = img.Map

    y; a
    while h -= 1 > 0:
        while True:  # was: for(x = w; x > 0; x--)  TODO(snake): figure out what this loop does
            *cp += 1 = PACK(Map[*r += 1], Map[*g += 1], Map[*b += 1])
        SKEW(r, g, b, fromskew)
        cp += toskew

#
# 8-bit unpacked samples => RGBA w/ associated alpha
def DECLARESepPutFunc(putRGBAAseparate8bittile):
    img; x; y
    while h -= 1 > 0:
        UNROLL8(w, NOP, *cp += 1 = PACK4(*r += 1, *g += 1, *b += 1, *a += 1))
        SKEW4(r, g, b, a, fromskew)
        cp += toskew

#
# 8-bit unpacked samples => RGBA w/ unassociated alpha
def DECLARESepPutFunc(putRGBUAseparate8bittile):
    img; y
    while h -= 1 > 0:
        uint32 rv, gv, bv, av
        while True:  # was: for(x = w; x-- > 0;)  TODO(snake): figure out what this loop does
            av = *a += 1
            rv = (*r += 1 * av) / 255
            gv = (*g += 1 * av) / 255
            bv = (*b += 1 * av) / 255
            *cp += 1 = PACK4(rv,gv,bv,av)
        SKEW4(r, g, b, a, fromskew)
        cp += toskew

#
# 16-bit unpacked samples => RGB
def DECLARESepPutFunc(putRGBseparate16bittile):
    wr = r
    wg = g
    wb = b

    img; y; a
    while h -= 1 > 0:
        for x in range(0, w):
            *cp += 1 = PACKW(*wr += 1, *wg += 1, *wb += 1)
        SKEW(wr, wg, wb, fromskew)
        cp += toskew

#
# 16-bit unpacked samples => RGBA w/ associated alpha
def DECLARESepPutFunc(putRGBAAseparate16bittile):
    wr = r
    wg = g
    wb = b
    wa = a

    img; y
    while h -= 1 > 0:
        for x in range(0, w):
            *cp += 1 = PACKW4(*wr += 1, *wg += 1, *wb += 1, *wa += 1)
        SKEW4(wr, wg, wb, wa, fromskew)
        cp += toskew

#
# 16-bit unpacked samples => RGBA w/ unassociated alpha
def DECLARESepPutFunc(putRGBUAseparate16bittile):
    wr = r
    wg = g
    wb = b
    wa = a

    img; y
    while h -= 1 > 0:
        uint32 r,g,b,a
        #
        # We shift alpha down four bits just in case unsigned
        # arithmetic doesn't handle the full range.
        # We still have plenty of accuracy, since the output is 8 bits.
        # So we have (r * 0xffff) * (a * 0xfff)) = r*a * (0xffff*0xfff)
        # Since we want r*a * 0xff for eight bit output,
        # we divide by (0xffff * 0xfff) / 0xff == 0x10eff.
        while True:  # was: for(x = w; x-- > 0;)  TODO(snake): figure out what this loop does
            a = *wa += 1 >> 4
            r = (*wr += 1 * a) / 0x10eff
            g = (*wg += 1 * a) / 0x10eff
            b = (*wb += 1 * a) / 0x10eff
            *cp += 1 = PACK4(r,g,b,a)
        SKEW4(wr, wg, wb, wa, fromskew)
        cp += toskew

#
# YCbCr -> RGB conversion and packing routines.  The colorspace
# conversion algorithm comes from the IJG v5a code; see below
# for more information on how it works.

YCbCrtoRGB = lambda dst, yc: {
Y = (yc); \
dst = PACK( \ clamptab[Y+Crrtab[Cr]], \ clamptab[Y + ((Cbgtab[Cb]+Crgtab[Cr])>>16)], \ clamptab[Y+Cbbtab[Cb]]); \
YCbCrSetup = True
ycbcr = img.ycbcr
\
Crrtab = ycbcr.Cr_r_tab
\
Cbbtab = ycbcr.Cb_b_tab
\
Crgtab = ycbcr.Cr_g_tab
\
Cbgtab = ycbcr.Cb_g_tab
\
clamptab = ycbcr.clamptab

#
# 8-bit packed YCbCr samples w/ 4,4 subsampling => RGB
def DECLAREContigPutFunc(putcontig8bitYCbCr44tile):
    YCbCrSetup
    cp1 = cp+w+toskew
    cp2 = cp1+w+toskew
    cp3 = cp2+w+toskew
    incr = 3*w+4*toskew

    y
    # XXX adjust fromskew
    while True:  # was: for(; h >= 4; h -= 4)  TODO(snake): figure out what this loop does
        x = w>>2
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            Cb = pp[16]
            Cr = pp[17]

            YCbCrtoRGB(cp [0], pp[ 0])
            YCbCrtoRGB(cp [1], pp[ 1])
            YCbCrtoRGB(cp [2], pp[ 2])
            YCbCrtoRGB(cp [3], pp[ 3])
            YCbCrtoRGB(cp1[0], pp[ 4])
            YCbCrtoRGB(cp1[1], pp[ 5])
            YCbCrtoRGB(cp1[2], pp[ 6])
            YCbCrtoRGB(cp1[3], pp[ 7])
            YCbCrtoRGB(cp2[0], pp[ 8])
            YCbCrtoRGB(cp2[1], pp[ 9])
            YCbCrtoRGB(cp2[2], pp[10])
            YCbCrtoRGB(cp2[3], pp[11])
            YCbCrtoRGB(cp3[0], pp[12])
            YCbCrtoRGB(cp3[1], pp[13])
            YCbCrtoRGB(cp3[2], pp[14])
            YCbCrtoRGB(cp3[3], pp[15])

            cp += 4, cp1 += 4, cp2 += 4, cp3 += 4
            pp += 18
        if not (x -= 1): break  # end of do-while
        cp += incr, cp1 += incr, cp2 += incr, cp3 += incr
        pp += fromskew

#
# 8-bit packed YCbCr samples w/ 4,2 subsampling => RGB
def DECLAREContigPutFunc(putcontig8bitYCbCr42tile):
    YCbCrSetup
    cp1 = cp+w+toskew
    incr = 2*toskew+w

    y
    # XXX adjust fromskew
    while True:  # was: for(; h >= 2; h -= 2)  TODO(snake): figure out what this loop does
        x = w>>2
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            Cb = pp[8]
            Cr = pp[9]

            YCbCrtoRGB(cp [0], pp[0])
            YCbCrtoRGB(cp [1], pp[1])
            YCbCrtoRGB(cp [2], pp[2])
            YCbCrtoRGB(cp [3], pp[3])
            YCbCrtoRGB(cp1[0], pp[4])
            YCbCrtoRGB(cp1[1], pp[5])
            YCbCrtoRGB(cp1[2], pp[6])
            YCbCrtoRGB(cp1[3], pp[7])

            cp += 4, cp1 += 4
            pp += 10
        if not (x -= 1): break  # end of do-while
        cp += incr, cp1 += incr
        pp += fromskew

#
# 8-bit packed YCbCr samples w/ 4,1 subsampling => RGB
def DECLAREContigPutFunc(putcontig8bitYCbCr41tile):
    YCbCrSetup

    y
    # XXX adjust fromskew
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        x = w>>2
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            Cb = pp[4]
            Cr = pp[5]

            YCbCrtoRGB(cp [0], pp[0])
            YCbCrtoRGB(cp [1], pp[1])
            YCbCrtoRGB(cp [2], pp[2])
            YCbCrtoRGB(cp [3], pp[3])

            cp += 4
            pp += 6
        if not (x -= 1): break  # end of do-while
        cp += toskew
        pp += fromskew
    if not (h -= 1): break  # end of do-while

#
# 8-bit packed YCbCr samples w/ 2,2 subsampling => RGB
def DECLAREContigPutFunc(putcontig8bitYCbCr22tile):
    YCbCrSetup
    cp1 = cp+w+toskew
    incr = 2*toskew+w

    y
    # XXX adjust fromskew
    while True:  # was: for(; h >= 2; h -= 2)  TODO(snake): figure out what this loop does
        x = w>>1
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            Cb = pp[4]
            Cr = pp[5]

            YCbCrtoRGB(cp [0], pp[0])
            YCbCrtoRGB(cp [1], pp[1])
            YCbCrtoRGB(cp1[0], pp[2])
            YCbCrtoRGB(cp1[1], pp[3])

            cp += 2, cp1 += 2
            pp += 6
        if not (x -= 1): break  # end of do-while
        cp += incr, cp1 += incr
        pp += fromskew

#
# 8-bit packed YCbCr samples w/ 2,1 subsampling => RGB
def DECLAREContigPutFunc(putcontig8bitYCbCr21tile):
    YCbCrSetup

    y
    # XXX adjust fromskew
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        x = w>>1
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            Cb = pp[2]
            Cr = pp[3]

            YCbCrtoRGB(cp[0], pp[0])
            YCbCrtoRGB(cp[1], pp[1])

            cp += 2
            pp += 4
        if not (x -= 1): break  # end of do-while
        cp += toskew
        pp += fromskew
    if not (h -= 1): break  # end of do-while

#
# 8-bit packed YCbCr samples w/ no subsampling => RGB
def DECLAREContigPutFunc(putcontig8bitYCbCr11tile):
    YCbCrSetup

    y
    # XXX adjust fromskew
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        x = w>>1
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            Cb = pp[1]
            Cr = pp[2]

            YCbCrtoRGB(*cp += 1, pp[0])

            pp += 3
        if not (x -= 1): break  # end of do-while
        cp += toskew
        pp += fromskew
    if not (h -= 1): break  # end of do-while
# #undef	YCbCrSetup
# #undef	YCbCrtoRGB

LumaRed = coeffs[0]
LumaGreen = coeffs[1]
LumaBlue = coeffs[2]
SHIFT = 16
FIX = lambda x: (IntFromFloatMacro(((x) * (1<<SHIFT) + 0.5)))
ONE_HALF = ((1<<(SHIFT-1)))

#
# Initialize the YCbCr->RGB conversion tables.  The conversion
# is done according to the 6.0 spec:
#
# R = Y + Cr*(2 - 2*LumaRed)
# B = Y + Cb*(2 - 2*LumaBlue)
# G =   Y
# - LumaBlue*Cb*(2-2*LumaBlue)/LumaGreen
# - LumaRed*Cr*(2-2*LumaRed)/LumaGreen
#
# To avoid floating point arithmetic the fractional constants that
# come out of the equations are represented as fixed point values
# in the range 0...2^16.  We also eliminate multiplications by
# pre-calculating possible values indexed by Cb and Cr (this code
# assumes conversion is being done for 8-bit samples).
void: "static" = None
def TIFFYCbCrToRGBInit(ycbcr, tif):
    clamptab: "TIFFRGBValue" = None
    coeffs: "float" = None
    i: "int" = None

    clamptab = ( ycbcr+TIFFroundup(len(TIFFYCbCrToRGB), len(long)))
    _TIFFmemset(clamptab, 0, 256); /* v < 0 => 0 */
    ycbcr.clamptab = (clamptab += 256)
    for i in range(0, 256):
        clamptab[i] = i
    _TIFFmemset(clamptab+256, 255, 2*256); /* v > 255 => 255 */
    TIFFGetFieldDefaulted(tif, TIFFTAG_YCBCRCOEFFICIENTS, coeffs)
    _TIFFmemcpy(ycbcr.coeffs, coeffs, 3*len(float))
    { float f1 = 2-2*LumaRed; int32 D1 = FIX(f1)
    f2 = LumaRed*f1/LumaGreen; int32 D2 = -FIX(f2)
    f3 = 2-2*LumaBlue; int32 D3 = FIX(f3)
    f4 = LumaBlue*f3/LumaGreen; int32 D4 = -FIX(f4)
    x: "int" = None

    ycbcr.Cr_r_tab = (clamptab + 3*256)
    ycbcr.Cb_b_tab = ycbcr.Cr_r_tab + 256
    ycbcr.Cr_g_tab = (ycbcr.Cb_b_tab + 256)
    ycbcr.Cb_g_tab = ycbcr.Cr_g_tab + 256
    #
    # i is the actual input pixel value in the range 0..255
    # Cb and Cr values are in the range -128..127 (actually
    # they are in a range defined by the ReferenceBlackWhite
    # tag) so there is some range shifting to do here when
    # constructing tables indexed by the raw pixel data.
    #
    # XXX handle ReferenceBlackWhite correctly to calculate
    # Cb/Cr values to use in constructing the tables.
    while True:  # was: for(i = 0, x = -128; i < 256; i++, x++)  TODO(snake): figure out what this loop does
        ycbcr.Cr_r_tab[i] = ((D1*x + ONE_HALF)>>SHIFT)
        ycbcr.Cb_b_tab[i] = ((D3*x + ONE_HALF)>>SHIFT)
        ycbcr.Cr_g_tab[i] = D2*x
        ycbcr.Cb_g_tab[i] = D4*x + ONE_HALF
# #undef	SHIFT
# #undef	ONE_HALF
# #undef	FIX
# #undef	LumaBlue
# #undef	LumaGreen
# #undef	LumaRed

tileContigRoutine: "static" = None
initYCbCrConversion(TIFFRGBAImage* img)
    uint16 hs, vs

    if img.ycbcr == None:
        img.ycbcr = _TIFFmalloc( TIFFroundup(len(TIFFYCbCrToRGB), len(long)) + 4*256*len(TIFFRGBValue) + 2*256*len(int) + 2*256*len(int32) )
        if img.ycbcr == None:
            TIFFError(TIFFFileName(img.tif), "No space for YCbCr->RGB conversion state")
            return (None)
        TIFFYCbCrToRGBInit(img.ycbcr, img.tif)
    else:
        coeffs: "float" = None

        TIFFGetFieldDefaulted(img.tif, TIFFTAG_YCBCRCOEFFICIENTS, coeffs)
        if _TIFFmemcmp(coeffs, img.ycbcr.coeffs, 3*len(float)) != 0:
            TIFFYCbCrToRGBInit(img.ycbcr, img.tif)
    #
    # The 6.0 spec says that subsampling must be
    # one of 1, 2, or 4, and that vertical subsampling
    # must always be <= horizontal subsampling; so
    # there are only a few possibilities and we just
    # enumerate the cases.
    TIFFGetFieldDefaulted(img.tif, TIFFTAG_YCBCRSUBSAMPLING, hs, vs)
    match (hs<<4)|vs:
        case 0x44:
            return (putcontig8bitYCbCr44tile)
        case 0x42:
            return (putcontig8bitYCbCr42tile)
        case 0x41:
            return (putcontig8bitYCbCr41tile)
        case 0x22:
            return (putcontig8bitYCbCr22tile)
        case 0x21:
            return (putcontig8bitYCbCr21tile)
        case 0x11:
            return (putcontig8bitYCbCr11tile)
    return (None)

#
# Greyscale images with less than 8 bits/sample are handled
# with a table to avoid lots of shifts and masks.  The table
# is setup so that put*bwtile (below) can retrieve 8/bitspersample
# pixel values simply by indexing into the table with one
# number.
int: "static" = None
makebwmap(TIFFRGBAImage* img)
    Map = img.Map
    bitspersample = img.bitspersample
    nsamples = 8 / bitspersample
    i: "int" = None
    p: "uint32" = None

    img.BWmap = _TIFFmalloc( 256*len(uint32 *)+(256*nsamples*len(uint32)))
    if img.BWmap == None:
        TIFFError(TIFFFileName(img.tif), "No space for B&W mapping table")
        return (0)
    p = (img.BWmap + 256)
    for i in range(0, 256):
        c: "TIFFRGBValue" = None
        img.BWmap[i] = p
        match bitspersample:
            GREY = lambda x: c = Map[x]; *p += 1 = PACK(c,c,c);
            case 1:
                GREY(i>>7)
            GREY((i>>6)&1)
            GREY((i>>5)&1)
            GREY((i>>4)&1)
            GREY((i>>3)&1)
            GREY((i>>2)&1)
            GREY((i>>1)&1)
            GREY(i&1)
            break
            case 2:
                GREY(i>>6)
            GREY((i>>4)&3)
            GREY((i>>2)&3)
            GREY(i&3)
            break
            case 4:
                GREY(i>>4)
            GREY(i&0xf)
            break
            case 8:
                GREY(i)
            break
        # #undef	GREY
    return (1)

#
# Construct a mapping table to convert from the range
# of the data samples to [0,255] --for display.  This
# process also handles inverting B&W images when needed.
int: "static" = None
setupMap(TIFFRGBAImage* img)
    int32 x, range

    range = ((1<<img.bitspersample)-1)
    img.Map = _TIFFmalloc((range+1) * len(TIFFRGBValue))
    if img.Map == None:
        TIFFError(TIFFFileName(img.tif), "No space for photometric conversion table")
        return (0)
    if img.photometric == PHOTOMETRIC_MINISWHITE:
        for x in range(0, range + 1):
            img.Map[x] = (((range - x) * 255) / range)
    else:
        for x in range(0, range + 1):
            img.Map[x] = ((x * 255) / range)
    if img.bitspersample <= 8 and (img.photometric == PHOTOMETRIC_MINISBLACK or img.photometric == PHOTOMETRIC_MINISWHITE):
        #
        # Use photometric mapping table to construct
        # unpacking tables for samples <= 8 bits.
        if not makebwmap(img):
            return (0)
        # no longer need Map, free it
        _TIFFfree(img.Map), img.Map = None
    return (1)

int: "static" = None
checkcmap(TIFFRGBAImage* img)
    r = img.redcmap
    g = img.greencmap
    b = img.bluecmap
    n = 1<<img.bitspersample

    while n -= 1 > 0:
        if *r += 1 >= 256 or *g += 1 >= 256 or *b += 1 >= 256:
            return (16)
    return (8)

void: "static" = None
cvtcmap(TIFFRGBAImage* img)
    r = img.redcmap
    g = img.greencmap
    b = img.bluecmap
    i: "long" = None

    while True:  # was: for(i = (1L<<img->bitspersample)-1; i >= 0; i--)  TODO(snake): figure out what this loop does
        CVT = lambda x: (((x)>>8))
        r[i] = CVT(r[i])
        g[i] = CVT(g[i])
        b[i] = CVT(b[i])
        # #undef	CVT

#
# Palette images with <= 8 bits/sample are handled
# with a table to avoid lots of shifts and masks.  The table
# is setup so that put*cmaptile (below) can retrieve 8/bitspersample
# pixel values simply by indexing into the table with one
# number.
int: "static" = None
makecmap(TIFFRGBAImage* img)
    bitspersample = img.bitspersample
    nsamples = 8 / bitspersample
    r = img.redcmap
    g = img.greencmap
    b = img.bluecmap
    p: "uint32" = None
    i: "int" = None

    img.PALmap = _TIFFmalloc( 256*len(uint32 *)+(256*nsamples*len(uint32)))
    if img.PALmap == None:
        TIFFError(TIFFFileName(img.tif), "No space for Palette mapping table")
        return (0)
    p = (img.PALmap + 256)
    for i in range(0, 256):
        c: "TIFFRGBValue" = None
        img.PALmap[i] = p
        CMAP = lambda x: c = x; *p += 1 = PACK(r[c]&0xff, g[c]&0xff, b[c]&0xff);
        match bitspersample:
            case 1:
                CMAP(i>>7)
            CMAP((i>>6)&1)
            CMAP((i>>5)&1)
            CMAP((i>>4)&1)
            CMAP((i>>3)&1)
            CMAP((i>>2)&1)
            CMAP((i>>1)&1)
            CMAP(i&1)
            break
            case 2:
                CMAP(i>>6)
            CMAP((i>>4)&3)
            CMAP((i>>2)&3)
            CMAP(i&3)
            break
            case 4:
                CMAP(i>>4)
            CMAP(i&0xf)
            break
            case 8:
                CMAP(i)
            break
        # #undef CMAP
    return (1)

#
# Construct any mapping table used
# by the associated put routine.
int: "static" = None
buildMap(TIFFRGBAImage* img)
    match img.photometric:
        case PHOTOMETRIC_RGB:
            case PHOTOMETRIC_YCBCR:
                case PHOTOMETRIC_SEPARATED:
                    if img.bitspersample == 8:
                        break
        # fall thru...
        case PHOTOMETRIC_MINISBLACK:
            case PHOTOMETRIC_MINISWHITE:
                if not setupMap(img):
                    return (0)
        break
        case PHOTOMETRIC_PALETTE:
            #
            # Convert 16-bit colormap to 8-bit (unless it looks
            # like an old-style 8-bit colormap).
            if checkcmap(img) == 16:
                cvtcmap(img)
        else:
            TIFFWarning(TIFFFileName(img.tif), "Assuming 8-bit colormap")
        #
        # Use mapping table and colormap to construct
        # unpacking tables for samples < 8 bits.
        if img.bitspersample <= 8 and not makecmap(img):
            return (0)
        break
    return (1)

#
# Select the appropriate conversion routine for packed data.
int: "static" = None
pickTileContigCase(TIFFRGBAImage* img)
    put = 0

    if buildMap(img):
        match img.photometric:
            case PHOTOMETRIC_RGB:
                match img.bitspersample:
                    case 8:
                        if not img.Map:
                            if img.alpha == EXTRASAMPLE_ASSOCALPHA:
                                put = putRGBAAcontig8bittile
                            elif img.alpha == EXTRASAMPLE_UNASSALPHA:
                                put = putRGBUAcontig8bittile
                            else:
                                put = putRGBcontig8bittile
                    else:
                        put = putRGBcontig8bitMaptile
                    break
                    case 16:
                        put = putRGBcontig16bittile
                    if not img.Map:
                        if img.alpha == EXTRASAMPLE_ASSOCALPHA:
                            put = putRGBAAcontig16bittile
                        elif img.alpha == EXTRASAMPLE_UNASSALPHA:
                            put = putRGBUAcontig16bittile
                    break
            break
            case PHOTOMETRIC_SEPARATED:
                if img.bitspersample == 8:
                    if not img.Map:
                        put = putRGBcontig8bitCMYKtile
                    else:
                        put = putRGBcontig8bitCMYKMaptile
            break
            case PHOTOMETRIC_PALETTE:
                match img.bitspersample:
                    case 8:
                        put = put8bitcmaptile
                        break
                    case 4:
                        put = put4bitcmaptile
                        break
                    case 2:
                        put = put2bitcmaptile
                        break
                    case 1:
                        put = put1bitcmaptile
                        break
            break
            case PHOTOMETRIC_MINISWHITE:
                case PHOTOMETRIC_MINISBLACK:
                    match img.bitspersample:
                        case 8:
                            put = putgreytile
                            break
                        case 4:
                            put = put4bitbwtile
                            break
                        case 2:
                            put = put2bitbwtile
                            break
                        case 1:
                            put = put1bitbwtile
                            break
            break
            case PHOTOMETRIC_YCBCR:
                if img.bitspersample == 8:
                    put = initYCbCrConversion(img)
            break
    return ((img.put.contig = put) != 0)

#
# Select the appropriate conversion routine for unpacked data.
#
# NB: we assume that unpacked single channel data is directed
# to the "packed routines.
int: "static" = None
pickTileSeparateCase(TIFFRGBAImage* img)
    put = 0

    if buildMap(img):
        match img.photometric:
            case PHOTOMETRIC_RGB:
                match img.bitspersample:
                    case 8:
                        if not img.Map:
                            if img.alpha == EXTRASAMPLE_ASSOCALPHA:
                                put = putRGBAAseparate8bittile
                            elif img.alpha == EXTRASAMPLE_UNASSALPHA:
                                put = putRGBUAseparate8bittile
                            else:
                                put = putRGBseparate8bittile
                    else:
                        put = putRGBseparate8bitMaptile
                    break
                    case 16:
                        put = putRGBseparate16bittile
                    if not img.Map:
                        if img.alpha == EXTRASAMPLE_ASSOCALPHA:
                            put = putRGBAAseparate16bittile
                        elif img.alpha == EXTRASAMPLE_UNASSALPHA:
                            put = putRGBUAseparate16bittile
                    break
            break
    return ((img.put.separate = put) != 0)

#
# Read a whole strip off data from the file, and convert to RGBA form.
# If this is the last strip, then it will only contain the portion of
# the strip that is actually within the image space.  The result is
# organized in bottom to top form.


int
def TIFFReadRGBAStrip(tif, row, raster):

    emsg = [None] * 1024  # was char[1024]
    img: "TIFFRGBAImage" = None
    ok: "int" = None
    uint32 rowsperstrip, rows_to_read

    if TIFFIsTiled( tif ):
        TIFFError(TIFFFileName(tif), "Can't use TIFFReadRGBAStrip() with tiled file.")
        return (0)

    TIFFGetFieldDefaulted(tif, TIFFTAG_ROWSPERSTRIP, rowsperstrip)
    if (row % rowsperstrip) != 0:
        TIFFError(TIFFFileName(tif), "Row passed to TIFFReadRGBAStrip() must be first in a strip.")
        return (0)

    if TIFFRGBAImageBegin(img, tif, 0, emsg):

        img.row_offset = row
        img.col_offset = 0

        if row + rowsperstrip > img.height:
            rows_to_read = img.height - row
        else:
            rows_to_read = rowsperstrip

        ok = TIFFRGBAImageGet(img, raster, img.width, rows_to_read )

        TIFFRGBAImageEnd(img)
    else:
        TIFFError(TIFFFileName(tif), emsg)
        ok = 0

    return (ok)

#
# Read a whole tile off data from the file, and convert to RGBA form.
# The returned RGBA data is organized from bottom to top of tile,
# and may include zeroed areas if the tile extends off the image.

int
def TIFFReadRGBATile(tif, col, row, raster):

    emsg = [None] * 1024  # was char[1024]
    img: "TIFFRGBAImage" = None
    ok: "int" = None
    uint32 tile_xsize, tile_ysize
    uint32 read_xsize, read_ysize
    i_row: "uint32" = None

    #
    # Verify that our request is legal - on a tile file, and on a
    # tile boundary.

    if not TIFFIsTiled( tif ):
        TIFFError(TIFFFileName(tif), "Can't use TIFFReadRGBATile() with stripped file.")
        return (0)

    TIFFGetFieldDefaulted(tif, TIFFTAG_TILEWIDTH, tile_xsize)
    TIFFGetFieldDefaulted(tif, TIFFTAG_TILELENGTH, tile_ysize)
    if (col % tile_xsize) != 0 or (row % tile_ysize) != 0:
        TIFFError(TIFFFileName(tif), "Row/col passed to TIFFReadRGBATile() must be top" "left corner of a tile.")
        return (0)

    #
    # Setup the RGBA reader.

    if not TIFFRGBAImageBegin(img, tif, 0, emsg):
        TIFFError(TIFFFileName(tif), emsg)
        return ( 0 )

    #
    # The TIFFRGBAImageGet() function doesn't allow us to get off the
    # edge of the image, even to fill an otherwise valid tile.  So we
    # figure out how much we can read, and fix up the tile buffer to
    # a full tile configuration afterwards.

    if row + tile_ysize > img.height:
        read_ysize = img.height - row
    else:
        read_ysize = tile_ysize

    if col + tile_xsize > img.width:
        read_xsize = img.width - col
    else:
        read_xsize = tile_xsize

    #
    # Read the chunk of imagery.

    img.row_offset = row
    img.col_offset = col

    ok = TIFFRGBAImageGet(img, raster, read_xsize, read_ysize )

    TIFFRGBAImageEnd(img)

    #
    # If our read was incomplete we will need to fix up the tile by
    # shifting the data around as if a full tile of data is being returned.
    #
    # This is all the more complicated because the image is organized in
    # bottom to top format.

    if read_xsize == tile_xsize and read_ysize == tile_ysize:
        return ( ok )

    for i_row in range(0, read_ysize):
        _TIFFmemcpy( raster + (tile_ysize - i_row - 1) * tile_xsize, raster + (read_ysize - i_row - 1) * read_xsize, read_xsize * len(uint32) )
        _TIFFmemset( raster + (tile_ysize - i_row - 1) * tile_xsize+read_xsize, 0, len(uint32) * (tile_xsize - read_xsize) )

    for i_row in range(read_ysize, tile_ysize):
        _TIFFmemset( raster + (tile_ysize - i_row - 1) * tile_xsize, 0, len(uint32) * tile_xsize )

    return (ok)
