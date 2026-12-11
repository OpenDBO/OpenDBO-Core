# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/d3d8/d3d8convrt.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/d3d8/d3d8convrt.c` (2171 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D8convrt.c                                                      *
# *
# Purpose : Converting to and from images to rasters                        *
# *

MIPCOLx = True
MIPCOLPALx = True
NOPAL4TEXTURESx = True
NOPAL8TEXTURESx = True

#
# Includes

import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from batype import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from barwtyp import *  # noqa: F403 (it is fine)
from baresour import *  # noqa: F403 (it is fine)
from baimage import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)
from baresamp import *  # noqa: F403 (it is fine)

from palquant import *  # noqa: F403 (it is fine)

from drvfns import *  # noqa: F403 (it is fine)

from d3d8convrt import *  # noqa: F403 (it is fine)
from d3d8raster import *  # noqa: F403 (it is fine)
from d3d8device import *  # noqa: F403 (it is fine)


#
# Global prototypes

#
# Local Types

# typedef RwUInt32 (*D3D8PixConvertFn)(RwRGBA *colIn)
# typedef void (*D3D8PixUnconvertFn)(RwRGBA *pixOut, RwUInt32 pixIn)

#
# Local (Static) Prototypes

#
# Globals (across program)

#
# Local (static) Globals

# #if defined(MIPCOL) || defined(MIPCOLPAL)  (preprocessor? i barely know her)
NUMMIPCOLS = 10

MipMapCol = [[0xff, 0x00, 0x00, 0xFF], /* Red */
# #endif /* defined(MIPCOL) || defined(MIPCOLPAL) */

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Conversion functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# _rwD3D8FindMSB
#
# On entry   : LONG
# On exit    : Bit number of MSB (-1 if 0)
RwInt32
_rwD3D8FindMSB(RwInt32 num)
    pos = -1

    RWFUNCTION(RWSTRING("_rwD3D8FindMSB"))

    while num:
        pos += 1
        num >>= 1

    RWRETURN(pos)

#
# _rwD3D8CheckRasterSize
#
# On entry   : width and height to check
void
_rwD3D8CheckRasterSize(RwInt32 *width, RwInt32 *height, RwUInt32 rasterFlags)
    RWFUNCTION(RWSTRING("_rwD3D8CheckRasterSize"))

    # Clamp the raster to the max texture size
    if *width > _RwD3D8DeviceCaps.MaxTextureWidth:
        *width = _RwD3D8DeviceCaps.MaxTextureWidth

    if *height > _RwD3D8DeviceCaps.MaxTextureHeight:
        *height = _RwD3D8DeviceCaps.MaxTextureHeight

    if (rasterFlags & rwRASTERTYPEMASK) == rwRASTERTYPENORMAL or (rasterFlags & rwRASTERFORMATMIPMAP) == 0:
        if (_RwD3D8DeviceCaps.TextureCaps & D3DPTEXTURECAPS_POW2) != 0 and (_RwD3D8DeviceCaps.TextureCaps & D3DPTEXTURECAPS_NONPOW2CONDITIONAL) == 0:
            # Make it a power of two (round down)
            *width = 1 << _rwD3D8FindMSB(*width)
            *height = 1 << _rwD3D8FindMSB(*height)
    else:
        if _RwD3D8DeviceCaps.TextureCaps & D3DPTEXTURECAPS_POW2:
            # Make it a power of two (round down)
            *width = 1 << _rwD3D8FindMSB(*width)
            *height = 1 << _rwD3D8FindMSB(*height)

    if _RwD3D8DeviceCaps.TextureCaps & D3DPTEXTURECAPS_SQUAREONLY:
        # Make it square of smallest dimension
        if *width < *height:
            *height = *width
        else:
            *width = *height

    RWRETURNVOID()

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# *
# - Pixel conversion -                            *
# *
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# rwD3D8ConvR8G8B8A8ToR5G5B5
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
rwD3D8ConvR8G8B8A8ToR5G5B5(RwRGBA *pixIn)
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("rwD3D8ConvR8G8B8A8ToR5G5B5"))

    pixOut = (0x00000000) | /* Err slam a 0 in here, it ain't used anyway */
    ((pixIn.red << 7) & 0x7C00) |
    ((pixIn.green << 2) & 0x03E0) |
    ((pixIn.blue >> 3) & 0x001F)

    RWRETURN(pixOut)

#
# rwD3D8ConvR8G8B8A8ToR5G6B5
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
rwD3D8ConvR8G8B8A8ToR5G6B5(RwRGBA *pixIn)
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("rwD3D8ConvR8G8B8A8ToR5G6B5"))

    pixOut = ((pixIn.red << 8) & 0xF800) |
    ((pixIn.green << 3) & 0x07E0) |
    (pixIn.blue >> 3)

    RWRETURN(pixOut)

#
# rwD3D8ConvR8G8B8A8ToA1R5G5B5
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
rwD3D8ConvR8G8B8A8ToA1R5G5B5(RwRGBA *pixIn)
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("rwD3D8ConvR8G8B8A8ToA1R5G5B5"))

    pixOut = ((pixIn.alpha << 8) & 0x8000) |
    ((pixIn.red << 7) & 0x7C00) |
    ((pixIn.green << 2) & 0x03E0) |
    (pixIn.blue >> 3)

    RWRETURN(pixOut)

#
# rwD3D8ConvR8G8B8A8ToA4R4G4B4
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
rwD3D8ConvR8G8B8A8ToA4R4G4B4(RwRGBA *pixIn)
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("rwD3D8ConvR8G8B8A8ToA4R4G4B4"))

    pixOut = ((pixIn.alpha << 8) & 0xF000) |
    ((pixIn.red << 4) & 0x0F00) |
    ((pixIn.green) & 0x00F0) |
    (pixIn.blue >> 4)

    RWRETURN(pixOut)

#
# rwD3D8ConvR8G8B8A8ToX8R8G8B8
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
rwD3D8ConvR8G8B8A8ToX8R8G8B8(RwRGBA *pixIn)
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("rwD3D8ConvR8G8B8A8ToX8R8G8B8"))

    pixOut = (((RwUInt32)0xFF << 24) & 0xFF000000) |
    ((pixIn.red << 16) & 0x00FF0000) |
    ((pixIn.green << 8) & 0x0000FF00) |
    (pixIn.blue)

    RWRETURN(pixOut)

#
# rwD3D8ConvR8G8B8A8ToA8R8G8B8
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
rwD3D8ConvR8G8B8A8ToA8R8G8B8(RwRGBA *pixIn)
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("rwD3D8ConvR8G8B8A8ToA8R8G8B8"))

    pixOut = ((pixIn.alpha << 24) & 0xFF000000) |
    ((pixIn.red << 16) & 0x00FF0000) |
    ((pixIn.green << 8) & 0x0000FF00) |
    (pixIn.blue)

    RWRETURN(pixOut)

#
# rwD3D8ConvR8G8B8A8ToL8
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
rwD3D8ConvR8G8B8A8ToL8(RwRGBA *pixIn)
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("rwD3D8ConvR8G8B8A8ToL8"))

    pixOut = ((pixIn.red * 30 + pixIn.green * 59 + pixIn.blue * 11) / 100)

    pixOut = ((pixOut * (pixIn.alpha)) / 0xff)

    RWRETURN(pixOut)
#
# _rwD3D8RGBToPixel
#
# Convert RwRGBA to device specific format
#
# On entry   : pixel - device specific colour out
# : col - colour to convert
# : format - pixel format
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D8RGBToPixel(void *pixelOut, void *colIn, RwInt32 format)
    rgba = colIn
    pixVal: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwD3D8RGBToPixel"))

    match format & rwRASTERFORMATPIXELFORMATMASK:
        case rwRASTERFORMATDEFAULT:
            # Default is 8888
            if not _rwD3D8RGBToPixel(pixVal, colIn, rwRASTERFORMAT8888):
                RWRETURN(False)
            break

        case rwRASTERFORMAT555:
            pixVal = rwD3D8ConvR8G8B8A8ToR5G5B5(rgba)
        break

        case rwRASTERFORMAT1555:
            pixVal = rwD3D8ConvR8G8B8A8ToA1R5G5B5(rgba)
        break

        case rwRASTERFORMAT565:
            pixVal = rwD3D8ConvR8G8B8A8ToR5G6B5(rgba)
        break

        case rwRASTERFORMAT4444:
            pixVal = rwD3D8ConvR8G8B8A8ToA4R4G4B4(rgba)
        break

        case rwRASTERFORMATLUM8:
            pixVal = rwD3D8ConvR8G8B8A8ToL8(rgba)
        break

        case rwRASTERFORMAT8888:
            pixVal = rwD3D8ConvR8G8B8A8ToA8R8G8B8(rgba)
        break

        case rwRASTERFORMAT888:
            pixVal = rwD3D8ConvR8G8B8A8ToX8R8G8B8(rgba)
        break

        case _:
            RWERROR((E_RW_INVRASTERFORMAT))
            RWRETURN(False)

    *pixelOut = pixVal

    RWRETURN(True)

#
# rwD3D8ConvR5G5B5ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
rwD3D8ConvR5G5B5ToR8G8B8A8(RwRGBA *pixOut, RwUInt32 pixIn)
    RWFUNCTION(RWSTRING("rwD3D8ConvR5G5B5ToR8G8B8A8"))

    pixOut.alpha = 0xFF
    pixOut.red = ((pixIn >> 7) & 0xF8)
    pixOut.green = ((pixIn >> 2) & 0xF8)
    pixOut.blue = ((pixIn << 3) & 0xF8)

    RWRETURNVOID()

#
# rwD3D8ConvR5G6B5ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
rwD3D8ConvR5G6B5ToR8G8B8A8(RwRGBA *pixOut, RwUInt32 pixIn)
    RWFUNCTION(RWSTRING("rwD3D8ConvR5G6B5ToR8G8B8A8"))

    pixOut.alpha = 0xFF
    pixOut.red = ((pixIn >> 8) & 0xF8)
    pixOut.green = ((pixIn >> 3) & 0xFC)
    pixOut.blue = ((pixIn << 3) & 0xF8)

    RWRETURNVOID()

#
# rwD3D8ConvA1R5G5B5ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
rwD3D8ConvA1R5G5B5ToR8G8B8A8(RwRGBA *pixOut, RwUInt32 pixIn)
    RWFUNCTION(RWSTRING("rwD3D8ConvA1R5G5B5ToR8G8B8A8"))

    if pixIn & 0x8000:
        pixOut.alpha = 0xFF
    else:
        pixOut.alpha = 0x00

    pixOut.red = ((pixIn >> 7) & 0xF8)
    pixOut.green = ((pixIn >> 2) & 0xF8)
    pixOut.blue = ((pixIn << 3) & 0xF8)

    RWRETURNVOID()

#
# rwD3D8ConvA4R4G4B4ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
rwD3D8ConvA4R4G4B4ToR8G8B8A8(RwRGBA *pixOut, RwUInt32 pixIn)
    RWFUNCTION(RWSTRING("rwD3D8ConvA4R4G4B4ToR8G8B8A8"))

    if (pixIn & 0xF000) == 0xF000:
        pixOut.alpha = 0xFF
    else:
        pixOut.alpha = ((pixIn >> 8) & 0xF0)

    pixOut.red = ((pixIn >> 4) & 0xF0)
    pixOut.green = ((pixIn >> 0) & 0xF0)
    pixOut.blue = ((pixIn << 4) & 0xF0)

    RWRETURNVOID()

#
# rwD3D8ConvX8R8G8B8ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
rwD3D8ConvX8R8G8B8ToR8G8B8A8(RwRGBA *pixOut, RwUInt32 pixIn)
    RWFUNCTION(RWSTRING("rwD3D8ConvX8R8G8B8ToR8G8B8A8"))

    pixOut.red = ((pixIn >> 16) & 0xFF)
    pixOut.green = ((pixIn >> 8) & 0xFF)
    pixOut.blue = ((pixIn) & 0xFF)
    pixOut.alpha = 0xFF

    RWRETURNVOID()

#
# rwD3D8ConvA8R8G8B8ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
rwD3D8ConvA8R8G8B8ToR8G8B8A8(RwRGBA *pixOut, RwUInt32 pixIn)
    RWFUNCTION(RWSTRING("rwD3D8ConvA8R8G8B8ToR8G8B8A8"))

    pixOut.alpha = ((pixIn >> 24) & 0xFF)
    pixOut.red = ((pixIn >> 16) & 0xFF)
    pixOut.green = ((pixIn >> 8) & 0xFF)
    pixOut.blue = ((pixIn) & 0xFF)


    RWRETURNVOID()

#
# rwD3D8ConvL8ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
rwD3D8ConvL8ToR8G8B8A8(RwRGBA *pixOut, RwUInt32 pixIn)
    RWFUNCTION(RWSTRING("rwD3D8ConvL8ToR8G8B8A8"))

    pixOut.alpha = 0xFF
    pixOut.red = (pixIn & 0xFF)
    pixOut.green = (pixIn & 0xFF)
    pixOut.blue = (pixIn & 0xFF)


    RWRETURNVOID()

#
# _rwD3D8PixelToRGB
#
# Convert device specific colour to RwRGBA
#
# On entry   : rgbOut - RwRGBA out
# : pixel - Pixel in
# : Pixel format
# On exit    : TRUE on success
RwBool
_rwD3D8PixelToRGB(void *rgbOut, void *pixel, RwInt32 format)
    rgba = rgbOut

    RWFUNCTION(RWSTRING("_rwD3D8PixelToRGB"))

    if format & rwRASTERFORMATPAL8:
        *rgba = *(pixel)
    else:
        match format & rwRASTERFORMATPIXELFORMATMASK:
            case rwRASTERFORMATDEFAULT:
                if not _rwD3D8PixelToRGB(rgba, pixel, rwRASTERFORMAT8888):
                    RWRETURN(False)
            break

            case rwRASTERFORMAT555:
                rwD3D8ConvR5G5B5ToR8G8B8A8(rgba, *pixel)
            break

            case rwRASTERFORMAT1555:
                rwD3D8ConvA1R5G5B5ToR8G8B8A8(rgba, *pixel)
            break

            case rwRASTERFORMAT565:
                rwD3D8ConvR5G6B5ToR8G8B8A8(rgba, *pixel)
            break

            case rwRASTERFORMAT4444:
                rwD3D8ConvA4R4G4B4ToR8G8B8A8(rgba, *pixel)
            break

            case rwRASTERFORMATLUM8:
                rwD3D8ConvL8ToR8G8B8A8(rgba, *pixel)
            break

            case rwRASTERFORMAT8888:
                rwD3D8ConvA8R8G8B8ToR8G8B8A8(rgba, *pixel)
            break

            case rwRASTERFORMAT888:
                rwD3D8ConvX8R8G8B8ToR8G8B8A8(rgba, *pixel)
            break

            case _:
                RWERROR((E_RW_INVRASTERFORMAT))
                RWRETURN(False)

    RWRETURN(True)


# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# *
# - Raster to image conversion -                       *
# *
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# rwD3D8SelectUnconvertFn
#
# On entry :
# On exit  :
D3D8PixUnconvertFn: "static" = None
rwD3D8SelectUnconvertFn(RwRasterFormat format)
    result = None

    RWFUNCTION(RWSTRING("rwD3D8SelectUnconvertFn"))

    match format & rwRASTERFORMATPIXELFORMATMASK:
        case rwRASTERFORMAT555:
            result = rwD3D8ConvR5G5B5ToR8G8B8A8
        break

        case rwRASTERFORMAT565:
            result = rwD3D8ConvR5G6B5ToR8G8B8A8
        break

        case rwRASTERFORMAT1555:
            result = rwD3D8ConvA1R5G5B5ToR8G8B8A8
        break

        case rwRASTERFORMAT4444:
            result = rwD3D8ConvA4R4G4B4ToR8G8B8A8
        break

        case rwRASTERFORMATLUM8:
            result = rwD3D8ConvL8ToR8G8B8A8
        break

        case rwRASTERFORMAT888:
            result = rwD3D8ConvX8R8G8B8ToR8G8B8A8
        break

        case rwRASTERFORMAT8888:
            result = rwD3D8ConvA8R8G8B8ToR8G8B8A8
        break

        case _:
            break

    RWRETURN(result)

#
# rwD3D8Image32GetFromRaster
#
# Convert raster into a 32bit image
#
# On entry   : image - destination image to receive the raster's image
# : raster - source raster to convert
#
# On exit    :
void: "static" = None
rwD3D8Image32GetFromRaster(RwImage *image, RwRaster *raster)
    RWFUNCTION(RWSTRING("rwD3D8Image32GetFromRaster"))

    match RwRasterGetDepth(raster):
        case 4:
            case 8:
                palette: "PALETTEENTRY" = None
                srcPixel: "RwUInt8" = None
                j: "RwInt32" = None

                # Get the palette and base pixel pointer
                palette = raster.palette

                if palette:
                    for j in range(0, raster.height):
                        i: "RwInt32" = None
                        dstPixel: "RwRGBA" = None

                        srcPixel = (raster.cpPixels + (raster.stride * j))
                        dstPixel = (image.cpPixels + (image.stride * j))

                        i = raster.width
                        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                            paletteEntry = &(palette[*srcPixel])

                            *(dstPixel) = *(paletteEntry)

                            srcPixel += 1
                            dstPixel += 1
                        while i -= 1:
                            pass  # TODO(snake): port the rest of this
                    else:
                        for j in range(0, raster.height):
                            i: "RwInt32" = None
                            dstPixel: "RwRGBA" = None

                            srcPixel = (raster.cpPixels + (raster.stride * j))
                            dstPixel = (image.cpPixels + (image.stride * j))

                            i = raster.width
                            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                                greyvalue = *srcPixel

                                *(dstPixel) = (0xff000000 |
                                (greyvalue << 16) |
                                (greyvalue << 8) |
                                (greyvalue))

                                srcPixel += 1
                                dstPixel += 1
                            while i -= 1:
                                pass  # TODO(snake): port the rest of this
            break

        case 16:
            srcPixel: "RwUInt16" = None
            dstPixel: "RwRGBA" = None
            RwInt32 j, i

            match RwRasterGetFormat(raster) & rwRASTERFORMATPIXELFORMATMASK:
                case rwRASTERFORMAT555:
                    for j in range(0, raster.height):
                        srcPixel = (raster.cpPixels + (raster.stride * j))
                        dstPixel = (image.cpPixels + (image.stride * j))

                        i = raster.width
                        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                            pixIn = *srcPixel

                            dstPixel.red = ((pixIn >> 7) & 0xF8)
                            dstPixel.green = ((pixIn >> 2) & 0xF8)
                            dstPixel.blue = ((pixIn << 3) & 0xF8)
                            dstPixel.alpha = 0xFF

                            srcPixel += 1
                            dstPixel += 1
                        while i -= 1:
                            pass  # TODO(snake): port the rest of this
                    break

                case rwRASTERFORMAT565:
                    for j in range(0, raster.height):
                        srcPixel = (raster.cpPixels + (raster.stride * j))
                        dstPixel = (image.cpPixels + (image.stride * j))

                        i = raster.width
                        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                            pixIn = *srcPixel

                            dstPixel.red = ((pixIn >> 8) & 0xF8)
                            dstPixel.green = ((pixIn >> 3) & 0xFC)
                            dstPixel.blue = ((pixIn << 3) & 0xF8)
                            dstPixel.alpha = 0xFF

                            srcPixel += 1
                            dstPixel += 1
                        while i -= 1:
                            pass  # TODO(snake): port the rest of this
                    break

                case rwRASTERFORMAT1555:
                    for j in range(0, raster.height):
                        srcPixel = (raster.cpPixels + (raster.stride * j))
                        dstPixel = (image.cpPixels + (image.stride * j))

                        i = raster.width
                        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                            pixIn = *srcPixel

                            dstPixel.red = ((pixIn >> 7) & 0xF8)
                            dstPixel.green = ((pixIn >> 2) & 0xF8)
                            dstPixel.blue = ((pixIn << 3) & 0xF8)

                            if pixIn & 0x8000:
                                dstPixel.alpha = 0xFF
                            else:
                                dstPixel.alpha = 0x00

                            srcPixel += 1
                            dstPixel += 1
                        while i -= 1:
                            pass  # TODO(snake): port the rest of this
                    break

                case rwRASTERFORMAT4444:
                    for j in range(0, raster.height):
                        srcPixel = (raster.cpPixels + (raster.stride * j))
                        dstPixel = (image.cpPixels + (image.stride * j))

                        i = raster.width
                        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                            pixIn = *srcPixel

                            dstPixel.red = ((pixIn >> 4) & 0xF0)
                            dstPixel.green = ((pixIn >> 0) & 0xF0)
                            dstPixel.blue = ((pixIn << 4) & 0xF0)

                            if (pixIn & 0xF000) == 0xF000:
                                dstPixel.alpha = 0xFF
                            else:
                                dstPixel.alpha = ((pixIn >> 8) & 0xF0)

                            srcPixel += 1
                            dstPixel += 1
                        while i -= 1:
                            pass  # TODO(snake): port the rest of this
                    break
        break

        case 24:
            case 32:
                srcPixel: "RwUInt32" = None
                dstPixel: "RwRGBA" = None
                RwInt32 j, i

                if (RwRasterGetFormat(raster) & rwRASTERFORMATPIXELFORMATMASK)==rwRASTERFORMAT888:
                    for j in range(0, raster.height):
                        srcPixel = (raster.cpPixels + (raster.stride * j))
                        dstPixel = (image.cpPixels + (image.stride * j))

                        i = raster.width
                        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                            pixIn = *srcPixel

                            srcPixel += 1

                            dstPixel.red = ((pixIn >> 16) & 0xFF)
                            dstPixel.green = ((pixIn >> 8) & 0xFF)
                            dstPixel.blue = ((pixIn) & 0xFF)
                            dstPixel.alpha = 0xFF

                            dstPixel += 1
                        while i -= 1:
                            pass  # TODO(snake): port the rest of this
                    elif (RwRasterGetFormat(raster) & rwRASTERFORMATPIXELFORMATMASK)==rwRASTERFORMAT8888:
                        for j in range(0, raster.height):
                            srcPixel = (raster.cpPixels + (raster.stride * j))
                            dstPixel = (image.cpPixels + (image.stride * j))

                            i = raster.width
                            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                                pixIn = *srcPixel

                                srcPixel += 1

                                dstPixel.red = ((pixIn >> 16) & 0xFF)
                                dstPixel.green = ((pixIn >> 8) & 0xFF)
                                dstPixel.blue = ((pixIn) & 0xFF)
                                dstPixel.alpha = (pixIn >> 24)

                                dstPixel += 1
                            while i -= 1:
                                pass  # TODO(snake): port the rest of this
            break

        case _:
            RWERROR((E_RW_INVRASTERDEPTH))
        break

    RWRETURNVOID()

#
# rwD3D8Image8GetFromRaster
#
# Convert raster into a palettized image
#
# On entry   : image - destination image to receive the raster's image
# : raster - source raster to convert
#
# On exit    :
void: "static" = None
rwD3D8Image8GetFromRaster(RwImage *image, RwRaster *raster)
    RWFUNCTION(RWSTRING("rwD3D8Image8GetFromRaster"))

    match RwRasterGetDepth(raster):
        case 8:
            y: "RwInt32" = None
            rasExt: "_rwD3D8RasterExt" = None

            # Get the raster plugin data
            rasExt = RASTEREXTFROMRASTER(raster)

            # 8 bit image
            if image.stride == raster.stride and raster.width == raster.stride:
                srcPixel: "RwUInt8" = None
                dstPixel: "RwUInt8" = None

                srcPixel = raster.cpPixels
                dstPixel = image.cpPixels

                memcpy(dstPixel, srcPixel, raster.height * raster.width)
            else:
                for y in range(0, raster.height):
                    srcPixel: "RwUInt8" = None
                    dstPixel: "RwUInt8" = None

                    srcPixel = raster.cpPixels + (raster.stride * y)
                    dstPixel = image.cpPixels + (image.stride * y)

                    memcpy(dstPixel, srcPixel, raster.width)

            # Set the palette
            if raster.palette:
                memcpy(image.palette, raster.palette, len(RwRGBA) * 256)
            else:
                for y in range(0, 256):
                    image.palette[y].red = y
                    image.palette[y].green = y
                    image.palette[y].blue = y
                    image.palette[y].alpha = 0xff
        break

        case 16:
            case 24:
                case 32:
                    RWERROR((E_RW_DEVICEERROR, RWSTRING("Conversion from non palettised rasters to 8bit images is not supported")))
        break

        case _:
            RWERROR((E_RW_INVRASTERDEPTH))
        break

    RWRETURNVOID()

#
# _rwD3D8ImageGetFromRaster
#
# Convert raster to image
#
# On entry   : image - destination image to receive the raster's image
# : raster - source raster to convert
# On exit    : TRUE on success
RwBool
_rwD3D8ImageGetFromRaster(void *imageIn, void *rasterIn, RwInt32 unused3 __RWUNUSED__)
    image = imageIn
    raster = rasterIn
    rasterLocked = False
    paletteLocked = False
    rasExt: "_rwD3D8RasterExt" = None

    RWFUNCTION(RWSTRING("_rwD3D8ImageGetFromRaster"))

    # Check if raster is compressed and fail
    rasExt = RASTEREXTFROMCONSTRASTER(raster)
    if rasExt.dxtFormat:
        RWERROR((E_RW_DEVICEERROR, RWSTRING("Conversion from compressed rasters is not supported.")))

        RWRETURN(False)

    # Lock the raster if it isn't already locked
    if not (raster.privateFlags & rwRASTERPIXELLOCKEDREAD):
        RwRasterLock(raster, 0, rwRASTERLOCKREAD)
        rasterLocked = True

    # If the raster is palletized then lock the palette
    if RwRasterGetFormat(raster) & (rwRASTERFORMATPAL4 | rwRASTERFORMATPAL8):
        if not (raster.privateFlags & rwRASTERPALETTELOCKEDREAD):
            RwRasterLockPalette(raster, rwRASTERLOCKREAD)
            paletteLocked = True

    # Only 32Bit Images from rasters are supported
    if 32 == RwImageGetDepth(image):
        rwD3D8Image32GetFromRaster(image, raster)
    elif 8 == RwImageGetDepth(image):
        rwD3D8Image8GetFromRaster(image, raster)
    else:
        RWERROR((E_RW_DEVICEERROR, RWSTRING("Conversion from rasters to 4bit images is not supported")))

    # Unlock the palette if it was locked above
    if True == paletteLocked:
        RwRasterUnlockPalette(raster)

    # Unlock the raster if it was locked above
    if True == rasterLocked:
        RwRasterUnlock(raster)

    # Something went wrong
    RWRETURN(True)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# *
# - Finding an appropriate raster format -                  *
# *
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# rwD3D8ImageFindFormat
#
# Finds a raster format from analyzing the images pixels
#
# On entry   : Image - The image to analyze.
# : format - The variable to hold the returned format.
# On exit    :
RwUInt32: "static" = None
rwD3D8ImageFindFormat(RwImage *image)
    depth: "RwInt32" = None
    format: "RwUInt32" = None

    RWFUNCTION(RWSTRING("rwD3D8ImageFindFormat"))

    depth = RwImageGetDepth(image)

    if (4 == depth) or (8 == depth):
        width = RwImageGetWidth(image)
        height = RwImageGetHeight(image)
        cpIn = image.cpPixels
        rpPal = image.palette
        y: "RwInt32" = None
        paletteHasAlpha: "RwBool" = None

        #
        # 4 & 8bit palettized images always have 32bit palettes, X888 or 8888

        # First: check palette for transparent colors
        paletteHasAlpha = False
        if 4 == depth:
            for y in range(0, 16):
                if 0xFF != rpPal[y].alpha:
                    paletteHasAlpha = True
                    break
        else:
            for y in range(0, 256):
                if 0xFF != rpPal[y].alpha:
                    paletteHasAlpha = True
                    break

        if paletteHasAlpha:
            for y in range(0, height):
                cpInCur = cpIn
                x: "RwInt32" = None

                for x in range(0, width):
                    # Is there any alpha
                    if 0xFF != rpPal[*cpInCur].alpha:
                        if 4 == depth:
                            # #ifndef NOPAL4TEXTURES
                            format = rwRASTERFORMAT8888 | rwRASTERFORMATPAL4
                            # #else /* NOPAL4TEXTURES*/
                            format = rwRASTERFORMAT8888
                            # #endif /* NOPAL4TEXTURES */
                        else:
                            # #ifndef NOPAL8TEXTURES
                            format = rwRASTERFORMAT8888 | rwRASTERFORMATPAL8
                            # #else /* NOPAL8TEXTURES*/
                            format = rwRASTERFORMAT8888
                            # #endif /* NOPAL8TEXTURES */

                        RWRETURN(format)

                    # Next pixel
                    cpInCur += 1

                cpIn += RwImageGetStride(image)

        if 4 == depth:
            # #ifndef NOPAL4TEXTURES
            format = rwRASTERFORMAT888 | rwRASTERFORMATPAL4
            # #else /* NOPAL4TEXTURES*/
            format = rwRASTERFORMAT888
            # #endif /* NOPAL4TEXTURES */
        else:
            # #ifndef NOPAL8TEXTURES
            format = rwRASTERFORMAT888 | rwRASTERFORMATPAL8
            # #else /* NOPAL8TEXTURES*/
            format = rwRASTERFORMAT888
            # #endif /* NOPAL8TEXTURES */
    else:
        width = RwImageGetWidth(image)
        height = RwImageGetHeight(image)
        cpIn = image.cpPixels
        y: "RwInt32" = None
        alphaBits = 0

        for y in range(0, height):
            rpInCur = cpIn
            x: "RwInt32" = None

            for x in range(0, width):
                if rpInCur.alpha < 0xff:
                    # lower 4 bits of the alpha channel are discarded in 4444
                    if rpInCur.alpha > 0xf:
                        alphaBits = 8
                        break
                    else:
                        alphaBits = 1

                # Next pixel
                rpInCur += 1

            if alphaBits >= 8:
                break

            cpIn += RwImageGetStride(image)

        if alphaBits >= 8:
            if _RwD3D8AdapterInformation.displayDepth > 16:
                if _rwD3D8CheckValidTextureFormat(D3DFMT_A8R8G8B8):
                    format = rwRASTERFORMAT8888
                elif _rwD3D8CheckValidTextureFormat(D3DFMT_A4R4G4B4):
                    format = rwRASTERFORMAT4444
                else:
                    format = rwRASTERFORMAT1555
            else:
                if _rwD3D8CheckValidTextureFormat(D3DFMT_A4R4G4B4):
                    format = rwRASTERFORMAT4444
                else:
                    format = rwRASTERFORMAT1555
        elif alphaBits:
            if _RwD3D8AdapterInformation.displayDepth > 16:
                if _rwD3D8CheckValidTextureFormat(D3DFMT_A8R8G8B8):
                    format = rwRASTERFORMAT8888
                else:
                    format = rwRASTERFORMAT1555
            else:
                format = rwRASTERFORMAT1555
        else:
            if _RwD3D8AdapterInformation.displayDepth > 16:
                if _rwD3D8CheckValidTextureFormat(D3DFMT_X8R8G8B8):
                    format = rwRASTERFORMAT888
                else:
                    format = rwRASTERFORMAT565
            else:
                format = rwRASTERFORMAT565

    RWRETURN(format)

#
# _rwD3D8ImageFindRasterFormat
#
# On entry   : Raster (OUT)
# : Image
# : Flags
# On exit    : TRUE on success
RwBool
_rwD3D8ImageFindRasterFormat(void *raster, void *image, RwInt32 flags)
    ras = raster
    im = image

    RWFUNCTION(RWSTRING("_rwD3D8ImageFindRasterFormat"))

    # Do the default thing first
    ras.width = im.width
    ras.height = im.height
    ras.depth = 0
    /* Use the default depth for now... */

    # Find the rasters format
    match flags & rwRASTERTYPEMASK:
        case rwRASTERTYPENORMAL:
            format: "RwUInt32" = None

            # Check size
            _rwD3D8CheckRasterSize(&(ras.width), &(ras.height), flags)

            # Find the image format
            format = rwD3D8ImageFindFormat(im)

            # rwRASTERTYPENORMAL - 'Linear' textures can not have mip maps
            RWASSERT(not ((rwRASTERFORMATMIPMAP | rwRASTERFORMATAUTOMIPMAP) & flags))

            # Only Mipmap if actually requested
            format |= flags & ~(rwRASTERFORMATMIPMAP | rwRASTERFORMATAUTOMIPMAP)

            # Check format
            RWRETURN(_rwD3D8CheckRasterFormat(raster, format | (flags & rwRASTERTYPEMASK)))

        case rwRASTERTYPETEXTURE:
            case rwRASTERTYPECAMERATEXTURE:
                format: "RwUInt32" = None

                # Check size
                _rwD3D8CheckRasterSize(&(ras.width), &(ras.height), flags)

                # Find the image format
                format = rwD3D8ImageFindFormat(im)

                # Only Mipmap if actually requested
                format |= flags & (rwRASTERFORMATMIPMAP | rwRASTERFORMATAUTOMIPMAP)

                # Check format
                RWRETURN(_rwD3D8CheckRasterFormat(raster, format | (flags & rwRASTERTYPEMASK)))

        case rwRASTERTYPECAMERA:
            case rwRASTERTYPEZBUFFER:
                # Just take the default case
                RWRETURN(_rwD3D8CheckRasterFormat(raster, flags))
        case _:
            # Don't know what one of those is...
            RWERROR((E_RW_INVRASTERFORMAT))

    RWRETURN(False)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# *
# - Image to raster conversion -                       *
# *
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# rwD3D8SelectConvertFn
#
# On entry :
# On exit  :
D3D8PixConvertFn: "static" = None
rwD3D8SelectConvertFn(RwRasterFormat format)
    result = None

    RWFUNCTION(RWSTRING("rwD3D8SelectConvertFn"))

    match format & rwRASTERFORMATPIXELFORMATMASK:
        case rwRASTERFORMAT555:
            result = rwD3D8ConvR8G8B8A8ToR5G5B5
        break

        case rwRASTERFORMAT565:
            result = rwD3D8ConvR8G8B8A8ToR5G6B5
        break

        case rwRASTERFORMAT1555:
            result = rwD3D8ConvR8G8B8A8ToA1R5G5B5
        break

        case rwRASTERFORMAT4444:
            result = rwD3D8ConvR8G8B8A8ToA4R4G4B4
        break

        case rwRASTERFORMATLUM8:
            result = rwD3D8ConvR8G8B8A8ToL8
        break

        case rwRASTERFORMAT888:
            result = rwD3D8ConvR8G8B8A8ToX8R8G8B8
        break

        case rwRASTERFORMAT8888:
            result = rwD3D8ConvR8G8B8A8ToA8R8G8B8
        break

        case _:
            break

    RWRETURN(result)

#
# D3D8PalettizeImage
#
# On entry   : srcImage - The image to palettize, must be 32Bit in depth.
# : depth - The depth of the palletized image.
#
# On exit    : An RwImage pointer to a new palletized image else NULL.
static RwImage *
def D3D8PalettizeImage(srcImage, depth):
    palQuant: "RwPalQuant" = None
    palImage: "RwImage" = None

    RWFUNCTION(RWSTRING("D3D8PalettizeImage"))
    RWASSERT(32 == RwImageGetDepth(srcImage))
    RWASSERT((4 == depth) | (8 == depth))

    # Create the new image
    palImage = RwImageCreate(RwImageGetWidth(srcImage), RwImageGetHeight(srcImage), depth)
    if not palImage:
        RWRETURN(None)

    # Allocate the pixels & palette
    RwImageAllocatePixels(palImage)

    if not RwPalQuantInit(palQuant):
        RWRETURN(None)

    # add all pixels from the image
    RwPalQuantAddImage(palQuant, srcImage, 1.0)
    RwPalQuantResolvePalette(RwImageGetPalette(palImage), (1 << depth), palQuant)

    # match images
    RwPalQuantMatchImage(RwImageGetPixels(palImage), RwImageGetStride(palImage), RwImageGetDepth(palImage), False, palQuant, srcImage)

    RwPalQuantTerm(palQuant)

    RWRETURN(palImage)

#
# rwD3D8RasterPalletizedSetFromImage
#
# On entry   : Raster
# : Image
#
# NOTE - CURRENTLY WE DON'T SUPPORT SETTING OF A PARTIAL RASTER
# HERE - IE, IF THE RASTER TO BE SET IS A SUB-RASTER
#
# On exit    :
void: "static" = None
rwD3D8RasterPalletizedSetFromImage(RwRaster *raster, RwImage *image)
    RWFUNCTION(RWSTRING("rwD3D8RasterPalletizedSetFromImage"))
    RWASSERT(raster)
    RWASSERT(image)

    if (RwRasterGetFormat(raster) & rwRASTERFORMATPIXELFORMATMASK) != rwRASTERFORMATLUM8:
        if (4 == image.depth) or (8 == image.depth):
            y: "RwInt32" = None
            rasExt: "_rwD3D8RasterExt" = None

            # Get the raster plugin data
            rasExt = RASTEREXTFROMRASTER(raster)

            # 8 bit image
            if image.stride == raster.stride and raster.width == raster.stride:
                srcPixel: "RwUInt8" = None
                dstPixel: "RwUInt8" = None

                srcPixel = image.cpPixels
                dstPixel = raster.cpPixels

                # #if defined(MIPCOLPAL)
                memset(dstPixel, (rasExt.lockedMipLevel % NUMMIPCOLS), raster.height * raster.width)
                # #else /* defined(MIPCOLPAL) */
                memcpy(dstPixel, srcPixel, raster.height * raster.width)
                # #endif /* defined(MIPCOLPAL) */
            else:
                for y in range(0, raster.height):
                    srcPixel: "RwUInt8" = None
                    dstPixel: "RwUInt8" = None

                    srcPixel = image.cpPixels + (image.stride * y)
                    dstPixel = raster.cpPixels + (raster.stride * y)

                    # #if defined(MIPCOLPAL)
                    memset(dstPixel, (rasExt.lockedMipLevel % NUMMIPCOLS), raster.width)
                    # #else /* defined(MIPCOLPAL) */
                    memcpy(dstPixel, srcPixel, raster.width)
                    # #endif /* defined(MIPCOLPAL) */

            # lockedMipLevel - set in _rwD3D8RasterLock
            if rasExt.lockedMipLevel == 0 and raster.palette:
                # #if defined(MIPCOLPAL)
                x: "RwInt32" = None
                palette: "PALETTEENTRY" = None

                # Get the palette
                palette = raster.palette

                # Set the palette
                while True:  # was: for(x = 0; x < (1 << image->depth); x++, palette++)  TODO(snake): figure out what this loop does
                    palette.peRed = (MipMapCol[x % NUMMIPCOLS].red)
                    palette.peGreen = (MipMapCol[x % NUMMIPCOLS].green)
                    palette.peBlue = (MipMapCol[x % NUMMIPCOLS].blue)
                    palette.peFlags = (MipMapCol[x % NUMMIPCOLS].alpha)
                # #else /* defined(MIPCOLPAL) */
                # Set the palette
                memcpy(raster.palette, image.palette, len(RwRGBA) * (1 << image.depth))
                # #endif /* defined(MIPCOLPAL) */
        else:
            palImage: "RwImage" = None
            rasExt: "_rwD3D8RasterExt" = None

            palImage = D3D8PalettizeImage(image, RwRasterGetDepth(raster))
            RWASSERT(palImage)

            if not palImage:
                RWRETURNVOID()

            rasExt = RASTEREXTFROMRASTER(raster)

            if rasExt.alpha:
                rasFormat: "RwInt32" = None

                rasFormat = rwD3D8ImageFindFormat(palImage)

                if (rasFormat & rwRASTERFORMATPIXELFORMATMASK) == rwRASTERFORMAT888:
                    raster.cFormat &= (~rwRASTERFORMAT8888)>>8

                    raster.cFormat |= (rwRASTERFORMAT888 >> 8)

                    rasExt.alpha = 0

            rwD3D8RasterPalletizedSetFromImage(raster, palImage)

            RwImageDestroy(palImage)
    else:
        RwInt32 y, x
        rasExt: "_rwD3D8RasterExt" = None

        # Get the raster plugin data
        rasExt = RASTEREXTFROMRASTER(raster)

        if (4 == image.depth) or (8 == image.depth):
            greyscale = [None] * 256  # was RwUInt8[256]

            x = (1 << image.depth)
            for y in range(0, x):
                pixIn = &(image.palette[y])
                pixOut = ((pixIn.red * 30 + pixIn.green * 59 + pixIn.blue * 11) / 100)

                greyscale[y] = ((pixOut * pixIn.alpha) / 0xff)

            for y in range(0, raster.height):
                srcPixel: "RwUInt8" = None
                dstPixel: "RwUInt8" = None

                srcPixel = (image.cpPixels + (image.stride * y))
                dstPixel = raster.cpPixels + (raster.stride * y)

                for x in range(0, raster.width):
                    *dstPixel = greyscale[*srcPixel]

                    srcPixel += 1
                    dstPixel += 1
        else:
            for y in range(0, raster.height):
                srcPixel: "RwRGBA" = None
                dstPixel: "RwUInt8" = None

                srcPixel = (image.cpPixels + (image.stride * y))
                dstPixel = raster.cpPixels + (raster.stride * y)

                for x in range(0, raster.width):
                    pixOut = ((srcPixel.red * 30 + srcPixel.green * 59 + srcPixel.blue * 11) / 100)

                    *dstPixel = ((pixOut * srcPixel.alpha) / 0xff)

                    srcPixel += 1
                    dstPixel += 1

    RWRETURNVOID()

#
# rwD3D8Raster16LinearSetFromImage
#
# On entry   : Raster
# : Image
#
# NOTE - CURRENTLY WE DON'T SUPPORT SETTING OF A PARTIAL RASTER
# HERE - IE, IF THE RASTER TO BE SET IS A SUB-RASTER
#
# On exit    : TRUE on success
void: "static" = None
rwD3D8Raster16LinearSetFromImage(RwRaster *ras, RwImage *image)
    rasExt: "_rwD3D8RasterExt" = None
    RwInt32 x, y

    RWFUNCTION(RWSTRING("rwD3D8Raster16LinearSetFromImage"))
    RWASSERT(ras)
    RWASSERT(image)

    rasExt = RASTEREXTFROMRASTER(ras)

    if (image.depth == 4) or (image.depth == 8):
        pal16 = [None] * 256  # was RwUInt16[256]
        convFn: "D3D8PixConvertFn" = None
        format = (RwRasterFormat)
        RwRasterGetFormat(ras)

        # Choose a pixel convertor function
        convFn = rwD3D8SelectConvertFn(format)
        RWASSERT(None != convFn)

        if image.depth == 4:
            for x in range(0, 16):
                # #if defined(MIPCOL)
                pal16[x] = convFn(MipMapCol[(rasExt.lockedMipLevel) % NUMMIPCOLS])
                # #else /* defined(MIPCOL) */
                pal16[x] = convFn(image.palette[x])
                # #endif /* defined(MIPCOL) */
        else:
            for x in range(0, 256):
                # #if defined(MIPCOL)
                pal16[x] = convFn(MipMapCol[(rasExt.lockedMipLevel) % NUMMIPCOLS])
                # #else /* defined(MIPCOL) */
                pal16[x] = convFn(image.palette[x])
                # #endif /* defined(MIPCOL) */

        for y in range(0, ras.height):
            srcPixel: "RwUInt8" = None
            dstPixel: "RwUInt16" = None

            srcPixel = image.cpPixels + (y * image.stride)
            dstPixel = ((((ras.cpPixels)) + (ras.stride * y)))

            for x in range(0, ras.width):
                *dstPixel = pal16[*srcPixel]

                srcPixel += 1
                dstPixel += 1
    elif image.depth == 32:
        srcPixel: "RwRGBA" = None
        dstPixel: "RwUInt16" = None

        # 32 bit image
        match RwRasterGetFormat(ras) & rwRASTERFORMATPIXELFORMATMASK:
            case rwRASTERFORMAT555:
                for y in range(0, ras.height):
                    srcPixel = (image.cpPixels + y * image.stride)
                    dstPixel = ((((ras.cpPixels)) + (ras.stride * y)))

                    for x in range(0, ras.width):
                        *dstPixel = (RwUInt16)
                        (((srcPixel.red << 7) & 0x7C00) | ((srcPixel.green << 2) & 0x03E0) | (srcPixel.blue >> 3))
                        srcPixel += 1
                        dstPixel += 1
            break

            case rwRASTERFORMAT565:
                for y in range(0, ras.height):
                    srcPixel = (image.cpPixels + y * image.stride)
                    dstPixel = ((((ras.cpPixels)) + (ras.stride * y)))

                    for x in range(0, ras.width):
                        *dstPixel = (RwUInt16)
                        (((srcPixel.red << 8) & 0xF800) | ((srcPixel.green << 3) & 0x07E0) | (srcPixel.blue >> 3))
                        srcPixel += 1
                        dstPixel += 1
            break

            case rwRASTERFORMAT1555:
                for y in range(0, ras.height):
                    srcPixel = (image.cpPixels + y * image.stride)
                    dstPixel = ((((ras.cpPixels)) + (ras.stride * y)))

                    for x in range(0, ras.width):
                        *dstPixel = (RwUInt16)
                        (((srcPixel.alpha << 8) & 0x8000) | ((srcPixel.red << 7) & 0x7C00) | ((srcPixel.green << 2) & 0x03E0) | (srcPixel.blue >> 3))
                        srcPixel += 1
                        dstPixel += 1
            break

            case rwRASTERFORMAT4444:
                for y in range(0, ras.height):
                    srcPixel = (image.cpPixels + y * image.stride)
                    dstPixel = ((((ras.cpPixels)) + (ras.stride * y)))

                    for x in range(0, ras.width):
                        *dstPixel = (RwUInt16)
                        (((srcPixel.alpha << 8) & 0xF000) | ((srcPixel.red << 4) & 0x0F00) | ((srcPixel.green) & 0x00F0) | (srcPixel.blue >> 4))
                        srcPixel += 1
                        dstPixel += 1
            break

    RWRETURNVOID()

#
# rwD3D8Raster24_32LinearSetFromImage
#
# On entry   : Raster
# : Image
#
# NOTE - CURRENTLY WE DON'T SUPPORT SETTING OF A PARTIAL RASTER
# HERE - IE, IF THE RASTER TO BE SET IS A SUB-RASTER
#
# On exit    :
void: "static" = None
rwD3D8Raster24_32LinearSetFromImage(RwRaster *ras, RwImage *image)
    RwInt32 x, y
    rasExt: "_rwD3D8RasterExt" = None
    alpha = 0

    RWFUNCTION(RWSTRING("rwD3D8Raster24_32LinearSetFromImage"))
    RWASSERT(ras)
    RWASSERT(image)

    if (4 == image.depth) or (8 == image.depth):
        pal32 = [None] * 256  # was RwUInt32[256]

        if (RwRasterGetFormat(ras) & rwRASTERFORMATPIXELFORMATMASK)==rwRASTERFORMAT888:
            alpha = 0xff

            for x in range(0, (1 << image.depth)):
                pixIn = &(image.palette[x])

                pal32[x] = ((RwUInt32)0xFF000000) |
                (pixIn.red << 16) |
                (pixIn.green << 8) |
                (pixIn.blue)

        elif (RwRasterGetFormat(ras) & rwRASTERFORMATPIXELFORMATMASK)==rwRASTERFORMAT8888:
            alpha = 0

            for x in range(0, (1 << image.depth)):
                pixIn = &(image.palette[x])

                pal32[x] = (pixIn.alpha << 24) |
                (pixIn.red << 16) |
                (pixIn.green << 8) |
                (pixIn.blue)

        for y in range(0, ras.height):
            srcPixel: "RwUInt8" = None
            dstPixel: "RwUInt32" = None

            srcPixel = image.cpPixels + (image.stride * y)
            dstPixel = (ras.cpPixels + (ras.stride * y))

            for x in range(0, ras.width):
                *dstPixel = pal32[*srcPixel]

                srcPixel += 1
                dstPixel += 1
    elif 32 == image.depth:
        # 32 bit image
        if (RwRasterGetFormat(ras) & rwRASTERFORMATPIXELFORMATMASK)==rwRASTERFORMAT888:
            alpha = 0xff

            for y in range(0, ras.height):
                srcPixel: "RwRGBA" = None
                dstPixel: "RwUInt32" = None

                srcPixel = (image.cpPixels + (image.stride * y))
                dstPixel = (ras.cpPixels + (ras.stride * y))

                for x in range(0, ras.width):
                    *dstPixel = ((RwUInt32)0xFF000000) |
                    (srcPixel.red << 16) |
                    (srcPixel.green << 8) |
                    (srcPixel.blue)

                    srcPixel += 1
                    dstPixel += 1
        elif (RwRasterGetFormat(ras) & rwRASTERFORMATPIXELFORMATMASK)==rwRASTERFORMAT8888:
            alpha = 0

            for y in range(0, ras.height):
                srcPixel: "RwRGBA" = None
                dstPixel: "RwUInt32" = None

                srcPixel = (image.cpPixels + (image.stride * y))
                dstPixel = (ras.cpPixels + (ras.stride * y))

                for x in range(0, ras.width):
                    *dstPixel = (srcPixel.alpha << 24) |
                    (srcPixel.red << 16) |
                    (srcPixel.green << 8) |
                    (srcPixel.blue)

                    srcPixel += 1
                    dstPixel += 1

    rasExt = RASTEREXTFROMRASTER(ras)

    if alpha<0xff:
        rasExt.alpha = 1

        # Only changed the parent if we have an alpha channel
        if ras != ras.parent:
            rasExtParent: "_rwD3D8RasterExt" = None

            rasExtParent = RASTEREXTFROMRASTER(ras.parent)

            rasExtParent.alpha = 1
    else:
        rasExt.alpha = 0

    RWRETURNVOID()

#
# _rwD3D8RasterSetFromImage
#
# The raster is only set if it has a valid pixel pointer
#
# On entry   : Raster (MODIFY)
# : Image
# : Flags
# On exit    : TRUE on success
RwBool
_rwD3D8RasterSetFromImage(void *rasterIn, void *image, RwInt32 unused3 __RWUNUSED__)
    img = image
    raster = rasterIn
    rasExt: "_rwD3D8RasterExt" = None
    rasFormat: "RwInt32" = None
    format: "RwInt32" = None
    rasterLocked = False
    paletteLocked = False
    imgSrc: "RwImage" = None

    RWFUNCTION(RWSTRING("_rwD3D8RasterSetFromImage"))

    rasExt = RASTEREXTFROMRASTER(raster)

    # Check if raster is compressed and fail
    if rasExt.dxtFormat:
        RWERROR((E_RW_DEVICEERROR, RWSTRING("Conversion to compressed rasters is not supported.")))

        RWRETURN(False)

    # Normal type rasters are created with alpha by default
    if raster.cType == rwRASTERTYPENORMAL:
        rasFormat = rwD3D8ImageFindFormat(img)
    else:
        rasFormat = RwRasterGetFormat(raster)

    # Check the alpha flag
    if _rwRasterConvTable[FMT2TBL(rasFormat)].alpha:
        rasExt.alpha = 1

        if raster != raster.parent:
            rasExtParent: "_rwD3D8RasterExt" = None

            rasExtParent = RASTEREXTFROMRASTER(raster.parent)

            rasExtParent.alpha = 1
    else:
        rasExt.alpha = 0

    # If the size is different, we need to rescale the image
    if raster.width != img.width or raster.height != img.height:
        imgSrc = RwImageCreateResample(img, raster.width, raster.height)
    else:
        imgSrc = img

    # What kind of raster do we have
    format = RwRasterGetFormat(raster)
    RWASSERT(rwRASTERFORMAT16 != format)
    RWASSERT(rwRASTERFORMAT24 != format)
    RWASSERT(rwRASTERFORMAT32 != format)

    # Check for an already existing lock
    if raster.privateFlags & rwRASTERPIXELLOCKEDWRITE:
        rasterLocked = True

    # Lock for write
    if not rasterLocked:
        if not RwRasterLock(raster, 0, rwRASTERLOCKWRITE | rwRASTERLOCKNOFETCH):
            RWRETURN(False)

    if format & (rwRASTERFORMATPAL4 | rwRASTERFORMATPAL8):
        if raster.privateFlags & rwRASTERPALETTELOCKEDWRITE:
            paletteLocked = True

        if not paletteLocked:
            if not RwRasterLockPalette(raster, rwRASTERLOCKWRITE | rwRASTERLOCKNOFETCH):
                RWRETURN(False)

    match RwRasterGetDepth(raster):
        case 4:
            case 8:
                # Palletized normal rasters can not be created so no need to check
                rwD3D8RasterPalletizedSetFromImage(raster, imgSrc)
        break

        case 16:
            rwD3D8Raster16LinearSetFromImage(raster, imgSrc)
        break

        case 24:
            case 32:
                rwD3D8Raster24_32LinearSetFromImage(raster, imgSrc)
        break

        case _:
            RWERROR((E_RW_INVRASTERDEPTH))
        break

    if format & (rwRASTERFORMATPAL4 | rwRASTERFORMATPAL8):
        if not paletteLocked:
            RwRasterUnlockPalette(raster)

    if not rasterLocked:
        RwRasterUnlock(raster)

    if imgSrc != img:
        RwImageDestroy(imgSrc)

    RWRETURN(True)
