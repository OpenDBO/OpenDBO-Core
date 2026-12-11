# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttiff/rttiff.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttiff/rttiff.c` (811 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# TIFF tool

#
# \ingroup  rttiff
# \page rttiffoverview RtTIFF Toolkit Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rttiff.h
# \li \b Libraries: rwcore, rttiff
# \li \b Plugin \b attachments: None
#
# \subsection tiffoverview Overview
# RtTIFF loads tiff files, currently on PC and PlayStation 2 only.
# It was added to support Maya users who wanted transparency in their textures.
# Otherwise, you should use another image format like PNG, BMP or RAS
# as they are more likely to work on more platforms.
#
# RtTIFF supports the following strip based TIFF formats only:
# (If you use Photoshop to save your TIFFs, you should be ok.)
# \li 8 bit RGB palette
# \li 8 bit grayscale
# \li 888  RGB
# \li 8888 RGBA
# \li LZWed, big or little endianed any of the above.

#
#
# File :     rttiff.c
#
# Abstract : Read TIFF files in as RwImages
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd. or
# Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 1998 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

#
# Includes

# Image handling
from libtiff.tiffiop import *  # noqa: F403 (it is fine)

#
# tiffcomp.h Line 154 defines INLINE in a really stupid way
# This screws up with the Sony headers, libdma.h, included by rwcore.h
# since it defines functions dozens of times in your library.
# So put it back the way Sony would have done it...
# #undef INLINE

# These MUST be included AFTER libtiff or on PS2 we get weird clashing
import rwcore  # surely this is on PyPI
import rpdbgerr  # surely this is on PyPI
from rttiff import *  # noqa: F403 (it is fine)

#
# Local Types

#
# Local (Static) Prototypes

#
# Local Defines

#
# Globals (across program)

#
# Local (static) Globals

RwBool: "static" = None
cvt_tiled_TIFF_to_RwImage(TIFF * tif, RwImage * image)
    raster: "uint8" = None
    /* retrieve RGBA image */
    uint32 width, height
    /* image width & height */
    uint32 tile_xsize, tile_ysize
    uint32 read_xsize, read_ysize
    uint32 row, col, tile
    ok = 1
    RWFUNCTION(RWSTRING("cvt_tiled_TIFF_to_RwImage"))

    #
    # Verify that our request is legal - on a tile file, and on a
    # tile boundary.

    if not TIFFIsTiled(tif):
        TIFFError(TIFFFileName(tif), "Can't use TIFFReadRGBATile() with stripped file.")
        RWRETURN( (0) )

    TIFFGetField(tif, TIFFTAG_IMAGEWIDTH, width)
    TIFFGetField(tif, TIFFTAG_IMAGELENGTH, height)
    TIFFGetField(tif, TIFFTAG_TILEWIDTH, tile_xsize)
    TIFFGetField(tif, TIFFTAG_TILELENGTH, tile_ysize)

    #
    # Allocate tile buffer
    raster = _TIFFmalloc(TIFFTileSize(tif))

    row = col = 0

    #
    # Loop over the tiles.
    while True:  # was: for(tile = 0; ok && tile < TIFFNumberOfTiles(tif); tile++)  TODO(snake): figure out what this loop does
        i_row: "uint32" = None

        # Read the tile into a buffer
        if not TIFFReadEncodedTile(tif, tile, raster, -1):
            ok = 0
            break

        #
        # Figure out the actual size of the tile
        if row + tile_ysize > height:
            read_ysize = height - row
        else:
            read_ysize = tile_ysize
        if col + tile_xsize > width:
            read_xsize = width - col
        else:
            read_xsize = tile_xsize

        #
        # Copy the result into the image

        for i_row in range(0, read_ysize):
            imageptr = RwImageGetPixels(image)

            imageptr +=
            (RwImageGetStride(image) * (row + i_row)) + (col)
            _TIFFmemcpy(imageptr, raster + tile_xsize * i_row, read_xsize)

        col += tile_xsize
        if col > width:
            col = 0
            row += tile_ysize

    _TIFFfree(raster)

    RWRETURN( ok )

RwBool: "static" = None
cvt_TIFF_by_strip_to_RwImage(TIFF * tif, RwImage * image)
    raster: "uint8" = None
    /* retrieve RGBA image */
    uint32 width, height
    /* image width & height */
    strip: "uint32" = None
    ok = 1
    uint32 rowsperstrip, rowstowrite, i_row
    RWFUNCTION(RWSTRING("cvt_TIFF_by_strip_to_RwImage"))

    TIFFGetField(tif, TIFFTAG_IMAGEWIDTH, width)
    TIFFGetField(tif, TIFFTAG_IMAGELENGTH, height)

    if not TIFFGetField(tif, TIFFTAG_ROWSPERSTRIP, rowsperstrip):
        TIFFError(TIFFFileName(tif), "Source image not in strips")
        RWRETURN( (0) )

    #
    # Loop over the strips.
    raster = _TIFFmalloc(TIFFStripSize(tif))
    for strip in range(0, TIFFNumberOfStrips(tif)):
        TIFFReadEncodedStrip(tif, strip, raster, -1)

        if strip == TIFFNumberOfStrips(tif) - 1:
            # last strip
            rowstowrite = height - (strip * rowsperstrip)
        else:
            rowstowrite = rowsperstrip

        #
        # Write out the result in a strip

        for i_row in range(0, rowstowrite):
            imageptr = RwImageGetPixels(image)

            imageptr +=
            (RwImageGetStride(image) * ((strip * rowsperstrip) + i_row))
            _TIFFmemcpy(imageptr, raster + width * i_row, width)

    _TIFFfree(raster)

    RWRETURN( ok )

RwBool: "static" = None
def TIFF_Get_Palette(tif, imagePal):
    uint16 *red_orig, *green_orig, *blue_orig
    index: "int" = None
    RWFUNCTION(RWSTRING("TIFF_Get_Palette"))

    if not TIFFGetField(tif, TIFFTAG_COLORMAP, red_orig, green_orig, blue_orig):
        TIFFError(TIFFFileName(tif), "Missing required \"Colormap\" tag")
        RWRETURN( (False) )

    for index in range(0, 256):
        imagePal[index].red = red_orig[index] >> 8
        imagePal[index].green = green_orig[index] >> 8
        imagePal[index].blue = blue_orig[index] >> 8
        imagePal[index].alpha = 255

    RWRETURN( (True) )

RwBool: "static" = None
cvt_RGBAtiled_TIFF_to_RwImage(TIFF * tif, RwImage * image)
    raster: "uint32" = None
    /* retrieve RGBA image */
    uint32 width, height
    /* image width & height */
    uint32 tile_xsize, tile_ysize
    uint32 read_xsize, read_ysize
    uint32 row, col
    ok = 1
    RWFUNCTION(RWSTRING("cvt_RGBAtiled_TIFF_to_RwImage"))

    #
    # Verify that our request is legal - on a tile file, and on a
    # tile boundary.

    if not TIFFIsTiled(tif):
        TIFFError(TIFFFileName(tif), "Can't use TIFFReadRGBATile() with stripped file.")
        RWRETURN( (0) )

    TIFFGetField(tif, TIFFTAG_IMAGEWIDTH, width)
    TIFFGetField(tif, TIFFTAG_IMAGELENGTH, height)
    TIFFGetField(tif, TIFFTAG_TILEWIDTH, tile_xsize)
    TIFFGetField(tif, TIFFTAG_TILELENGTH, tile_ysize)

    #
    # Allocate tile buffer
    raster =
    _TIFFmalloc(tile_xsize * tile_ysize * len(uint32))
    if raster == 0:
        TIFFError(TIFFFileName(tif), "No space for raster buffer")
        RWRETURN( (0) )

    #
    # Loop over the tiles.
    while True:  # was: for(col = 0; ok && col < width; col += tile_xsize)  TODO(snake): figure out what this loop does
        while True:  # was: for(row = 0; ok && row < height; row += tile_ysize)  TODO(snake): figure out what this loop does
            i_row: "uint32" = None

            # Read the strip into an RGBA array
            if not TIFFReadRGBATile(tif, col, row, raster):
                ok = 0
                break

            #
            # Figure out the actual size of the tile
            if row + tile_ysize > height:
                read_ysize = height - row
            else:
                read_ysize = tile_ysize
            if col + tile_xsize > width:
                read_xsize = width - col
            else:
                read_xsize = tile_xsize

            #
            # Copy the result into the image

            for i_row in range(0, read_ysize):
                imageptr = RwImageGetPixels(image)

                imageptr +=
                (RwImageGetStride(image) * (row + i_row)) +
                (col * 4)
                # TIFFReadRGBATile reads strips upside down so invert them here
                _TIFFmemcpy(imageptr, raster + tile_xsize * (read_ysize - i_row - 1), 4 * read_xsize)


    _TIFFfree(raster)

    RWRETURN( ok )

RwBool: "static" = None
cvt_TIFF_by_RGBAstrip_to_RwImage(TIFF * tif, RwImage * image)
    uint32 width, height
    /* image width & height */
    ok = 1
    rowsperstrip: "uint32" = None
    buf: "tdata_t" = None
    strip: "tstrip_t" = None
    image_row = 0
    imageBase = RwImageGetPixels(image)
    imageStride = RwImageGetStride(image)
    samplesperpixel: "RwUInt16" = None
    RWFUNCTION(RWSTRING("cvt_TIFF_by_RGBAstrip_to_RwImage"))

    TIFFGetField(tif, TIFFTAG_IMAGEWIDTH, width)
    TIFFGetField(tif, TIFFTAG_IMAGELENGTH, height)

    if not TIFFGetField(tif, TIFFTAG_ROWSPERSTRIP, rowsperstrip):
        TIFFError(TIFFFileName(tif), "Source image not in strips")
        RWRETURN( (0) )

    TIFFGetField(tif, TIFFTAG_SAMPLESPERPIXEL, samplesperpixel)

    buf = _TIFFmalloc(TIFFStripSize(tif))

    # tiff is stored in a bunch of strips with several rows each
    for strip in range(0, TIFFNumberOfStrips(tif)):
        strip_row: "uint32" = None
        stripRow: "RwInt8" = None

        #
        # Get a strip, endian corrected for this processor (hopefully?!)
        # (This seems to be the only method in which to correctly extract alpha channels
        # from Photoshop created TIFFs - TIFFReadRGBAStrip just ignores them.)
        if not TIFFReadEncodedStrip(tif, strip, buf, (tsize_t) - 1):
            ok = 0
            break

        # Not all strips have full # of rows! don't go past # contained in image
        while True:  # was: for(strip_row = 0; strip_row < rowsperstrip && image_row < height; strip_row++, image_row++)  TODO(snake): figure out what this loop does
            x: "uint32" = None

            RwUInt8 *byte =
            imageBase + imageStride * image_row

            stripRow =
            buf + width * samplesperpixel * strip_row

            # copy a row to our image
            for x in range(0, width):
                sample: "int" = None

                if samplesperpixel == 3:
                    # RGB only - make alpha opaque
                    for sample in range(0, 3):
                        byte[x * 4 + sample] =
                        stripRow[x * samplesperpixel + sample]

                    byte[x * 4 + sample] = 0xff
                else:
                    # We only care about RGBA - ignore additional channels/samples
                    for sample in range(0, 4):
                        byte[x * 4 + sample] =
                        stripRow[x * samplesperpixel + sample]
            /* rof */
        /* rof */
    /* rof */

    _TIFFfree(buf)

    RWRETURN( ok )

#
#
# Function:       RtTIFFImageRead
#
# Description:    Read a TIFF file (using libtiff) and return as an
# RwImage
#
# Parameters:     name of file to load
#
# Return Value:   RwImage * on success, or NULL on failure
#

#
# \ingroup rttiff
# \ref RtTIFFImageRead
# reads a TIFF file (using libtiff) and return this as an * RwImage
#
# \param imageName  name of file to load
#
# \return RwImage * on success, or NULL on failure
#
RwImage *
def RtTIFFImageRead(imageName):
    RWAPIFUNCTION(RWSTRING("RtTIFFImageRead"))
    RWASSERT(imageName)

    if imageName:
        tif: "TIFF" = None

        tif = TIFFOpen(imageName, "rb")

        if tif:
            RwUInt16 samplesperpixel, bitspersample,
            photometric: "planarconfig," = None

            RwInt32 width, height, depth
            image: "RwImage" = None

            TIFFGetField(tif, TIFFTAG_IMAGEWIDTH, width)
            TIFFGetField(tif, TIFFTAG_IMAGELENGTH, height)
            TIFFGetField(tif, TIFFTAG_BITSPERSAMPLE, bitspersample)
            TIFFGetField(tif, TIFFTAG_SAMPLESPERPIXEL, samplesperpixel)
            TIFFGetField(tif, TIFFTAG_PLANARCONFIG, planarconfig)
            TIFFGetField(tif, TIFFTAG_PHOTOMETRIC, photometric)

            if /* Too much messy bitmunching required for us to bother... */ (bitspersample != 8) /* Probably a palettized pic with separate alpha channel * - messy quantization required - no way Josenot , * Either that or somebody's been deleting channels in Photoshop * - too weird for my liking */ || (samplesperpixel == 2) /* Somebody's going to town with channels in Photoshop * RGBA is the max useful number for us. */ or (samplesperpixel > 4) /* Photoshop seems to write contig only * - does anything useful write separated TIFFs? * (our strip reader will break so we can't handle it) */ or (planarconfig != PLANARCONFIG_CONTIG) /* weird color models passing thru our strip reader will display a bit barf */ or (photometric != PHOTOMETRIC_MINISWHITE and photometric != PHOTOMETRIC_MINISBLACK and photometric != PHOTOMETRIC_PALETTE and photometric != PHOTOMETRIC_RGB):
                TIFFClose(tif)
                RWRETURN(None)

            depth = bitspersample * samplesperpixel

            if depth == 24:
                /* Rw can't do self - use a 32 with opaque alpha */
                depth = 32

            # Allocate the image
            image =
            RwImageCreate(width, height, depth)
            if image:
                imagePixels: "RwUInt8" = None
                imagePal: "RwRGBA" = None
                imageStride: "RwUInt32" = None
                convertSuccess = True

                if not RwImageAllocatePixels(image):
                    RwImageDestroy(image)
                    image = None

                    TIFFClose(tif)

                    RWRETURN(None)

                imagePixels = RwImageGetPixels(image)
                imagePal = RwImageGetPalette(image)
                imageStride = RwImageGetStride(image)

                if depth > 8:
                    if TIFFIsTiled(tif):
                        convertSuccess =
                        cvt_RGBAtiled_TIFF_to_RwImage(tif, image)
                    else:
                        convertSuccess =
                        cvt_TIFF_by_RGBAstrip_to_RwImage(tif, image)
                else:
                    photometric: "uint16" = None
                    i: "int" = None

                    TIFFGetField(tif, TIFFTAG_PHOTOMETRIC, photometric)
                    match photometric:
                        case PHOTOMETRIC_MINISWHITE:
                            for i in range(0, 256):
                                imagePal[i].red = 255 - i
                                imagePal[i].green = 255 - i
                                imagePal[i].blue = 255 - i
                                imagePal[i].alpha = 255
                        break
                        case PHOTOMETRIC_MINISBLACK:
                            for i in range(0, 256):
                                imagePal[i].red = i
                                imagePal[i].green = i
                                imagePal[i].blue = i
                                imagePal[i].alpha = 255
                        break
                        case PHOTOMETRIC_PALETTE:
                            # setup a palette
                            TIFF_Get_Palette(tif, imagePal)
                        break
                        case _:
                            convertSuccess = False

                    if convertSuccess:
                        if TIFFIsTiled(tif):
                            convertSuccess =
                            cvt_tiled_TIFF_to_RwImage(tif, image)
                        else:
                            convertSuccess =
                            cvt_TIFF_by_strip_to_RwImage(tif, image)


                if not convertSuccess:
                    RwImageDestroy(image)
                    image = None
                    TIFFClose(tif)
                    RWRETURN(None)

            TIFFClose(tif)

            RWRETURN(image)

        # Failed to open the file
        RWRETURN(None)

    RWERROR((E_RW_NULLP))
    RWRETURN(None)

RwImage *
def RtTIFFImageReadStream(stream, imageName):
    RWAPIFUNCTION(RWSTRING("RtTIFFImageRead"))
    RWASSERT(imageName)

    if imageName:
        tif: "TIFF" = None

        tif = TIFFOpenStream(stream, imageName, "rb")

        if tif:
            RwUInt16 samplesperpixel, bitspersample,
            photometric: "planarconfig," = None

            RwInt32 width, height, depth
            image: "RwImage" = None

            TIFFGetField(tif, TIFFTAG_IMAGEWIDTH, width)
            TIFFGetField(tif, TIFFTAG_IMAGELENGTH, height)
            TIFFGetField(tif, TIFFTAG_BITSPERSAMPLE, bitspersample)
            TIFFGetField(tif, TIFFTAG_SAMPLESPERPIXEL, samplesperpixel)
            TIFFGetField(tif, TIFFTAG_PLANARCONFIG, planarconfig)
            TIFFGetField(tif, TIFFTAG_PHOTOMETRIC, photometric)

            if /* Too much messy bitmunching required for us to bother... */ (bitspersample != 8) /* Probably a palettized pic with separate alpha channel * - messy quantization required - no way Josenot , * Either that or somebody's been deleting channels in Photoshop * - too weird for my liking */ || (samplesperpixel == 2) /* Somebody's going to town with channels in Photoshop * RGBA is the max useful number for us. */ or (samplesperpixel > 4) /* Photoshop seems to write contig only * - does anything useful write separated TIFFs? * (our strip reader will break so we can't handle it) */ or (planarconfig != PLANARCONFIG_CONTIG) /* weird color models passing thru our strip reader will display a bit barf */ or (photometric != PHOTOMETRIC_MINISWHITE and photometric != PHOTOMETRIC_MINISBLACK and photometric != PHOTOMETRIC_PALETTE and photometric != PHOTOMETRIC_RGB):
                RWRETURN(None)

            depth = bitspersample * samplesperpixel

            if depth == 24:
                /* Rw can't do self - use a 32 with opaque alpha */
                depth = 32

            # Allocate the image
            image =
            RwImageCreate(width, height, depth)
            if image:
                imagePixels: "RwUInt8" = None
                imagePal: "RwRGBA" = None
                imageStride: "RwUInt32" = None
                convertSuccess = True

                if not RwImageAllocatePixels(image):
                    RwImageDestroy(image)
                    image = None

                    RWRETURN(None)

                imagePixels = RwImageGetPixels(image)
                imagePal = RwImageGetPalette(image)
                imageStride = RwImageGetStride(image)

                if depth > 8:
                    if TIFFIsTiled(tif):
                        convertSuccess =
                        cvt_RGBAtiled_TIFF_to_RwImage(tif, image)
                    else:
                        convertSuccess =
                        cvt_TIFF_by_RGBAstrip_to_RwImage(tif, image)
                else:
                    photometric: "uint16" = None
                    i: "int" = None

                    TIFFGetField(tif, TIFFTAG_PHOTOMETRIC, photometric)
                    match photometric:
                        case PHOTOMETRIC_MINISWHITE:
                            for i in range(0, 256):
                                imagePal[i].red = 255 - i
                                imagePal[i].green = 255 - i
                                imagePal[i].blue = 255 - i
                                imagePal[i].alpha = 255
                        break
                        case PHOTOMETRIC_MINISBLACK:
                            for i in range(0, 256):
                                imagePal[i].red = i
                                imagePal[i].green = i
                                imagePal[i].blue = i
                                imagePal[i].alpha = 255
                        break
                        case PHOTOMETRIC_PALETTE:
                            # setup a palette
                            TIFF_Get_Palette(tif, imagePal)
                        break
                        case _:
                            convertSuccess = False

                    if convertSuccess:
                        if TIFFIsTiled(tif):
                            convertSuccess =
                            cvt_tiled_TIFF_to_RwImage(tif, image)
                        else:
                            convertSuccess =
                            cvt_TIFF_by_strip_to_RwImage(tif, image)


                if not convertSuccess:
                    RwImageDestroy(image)
                    image = None
                    RWRETURN(None)

            RWRETURN(image)

        # Failed to open the file
        RWRETURN(None)

    RWERROR((E_RW_NULLP))
    RWRETURN(None)
