# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/common/imrascnv.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/common/imrascnv.c` (1325 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : imrascnv.c                                                    *
# *
# Purpose : Raster/Image conversion                                       *
# *

#
# Includes

import stdlib  # surely this is on PyPI
import stdio  # surely this is on PyPI
import string  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from baraster import *  # noqa: F403 (it is fine)
from baimage import *  # noqa: F403 (it is fine)
from barwtyp import *  # noqa: F403 (it is fine)

# String abstraction API for unicode support
from rwstring import *  # noqa: F403 (it is fine)

# This files header
from imrascnv import *  # noqa: F403 (it is fine)


#
# Local Defines

# Colour the levels of a mip map so they can be seen
SHOWLEVELx = True

#
# Local Types

#
# Local (Static) Prototypes

#
# Globals (across program)

#
# Local (static) Globals

static mipmapPixFn mipmapPixFns[32] =
{None, /* 1 */
None, /* 2 */
None, /* 3 */
None, /* 4 */
None, /* 5 */
None, /* 6 */
None, /* 7 */
_rwRGBAFromImage8, /* 8 */
None, /* 9 */
None, /* 10 */
None, /* 11 */
None, /* 12 */
None, /* 13 */
None, /* 14 */
None, /* 15 */
None, /* 16 */
None, /* 17 */
None, /* 18 */
None, /* 19 */
None, /* 20 */
None, /* 21 */
None, /* 22 */
None, /* 23 */
None, /* 24 */
None, /* 25 */
None, /* 26 */
None, /* 27 */
None, /* 28 */
None, /* 29 */
None, /* 30 */
None, /* 31 */
_rwRGBAFromImage32}
/* 32 */

#
# Functions

#
# rwRGBAFromImage8
#
# Extracts from an 8 bit image a mip mapped pixel
#
# On entry   : RwRGBA
# : Pixel pointer
# : Image
# : Size (as a power of 2 (1==2 pixels))
# On exit    :

void
_rwRGBAFromImage8(RwRGBA *colOut, const RwUInt8 *pixel, const RwImage *image, RwInt32 size)
    RwInt32 red, green, blue, alpha
    RwInt32 x, y
    palette = RwImageGetPalette(image)
    useSize = (1 << size)

    RWFUNCTION(RWSTRING("_rwRGBAFromImage8"))

    red = green = blue = alpha = 0
    for y in range(0, useSize):
        cur = pixel
        for x in range(0, useSize):
            colIn = &palette[*cur]

            red += colIn.red
            green += colIn.green
            blue += colIn.blue
            alpha += colIn.alpha

            cur += 1

        pixel += RwImageGetStride(image)

    size += size

    # Divide by the area (length squared)
    colOut.red = (red >> size)
    colOut.green = (green >> size)
    colOut.blue = (blue >> size)
    colOut.alpha = (alpha >> size)

    # #ifdef SHOWLEVEL  (preprocessor? i barely know her)
    if size & 2:
        colOut.red = 255
    if size & 4:
        colOut.green = 255
    if size & 8:
        colOut.blue = 255
    # #endif /* SHOWLEVEL */

    RWRETURNVOID()

#
# rwRGBAFromImage32
#
# Extracts from a 32 bit image a mip mapped pixel
#
# On entry   : RwRGBA
# : Pixel pointer
# : Image
# : Size (as a power of 2 (1==2 pixels))
# On exit    :

void
_rwRGBAFromImage32(RwRGBA *colOut, const RwUInt8 *pixel, const RwImage *image, RwInt32 size)
    RwInt32 red, green, blue, alpha
    RwInt32 x, y
    useSize = (1 << size)

    RWFUNCTION(RWSTRING("_rwRGBAFromImage32"))

    red = green = blue = alpha = 0
    for y in range(0, useSize):
        cur = pixel
        for x in range(0, useSize):
            red += cur.red
            green += cur.green
            blue += cur.blue
            alpha += cur.alpha

            cur += 1

        pixel += RwImageGetStride(image)

    size += size

    # Divide by the area (length squared)
    colOut.red = (red >> size)
    colOut.green = (green >> size)
    colOut.blue = (blue >> size)
    colOut.alpha = (alpha >> size)

    # #ifdef SHOWLEVEL
    if size & 2:
        colOut.red = 255
    if size & 4:
        colOut.green = 255
    if size & 8:
        colOut.blue = 255
    # #endif /* SHOWLEVEL */

    RWRETURNVOID()

#
# rwImageFindAlphaType
#
# Extracts from an 32 bit image a mip mapped pixel
#
# On entry   : RwRGBA
# : Pixel pointer
# : Image
# : Size (as a power of 2 (1==2 pixels))
# On exit    :

rwImageAlphaType
_rwImageFindAlphaType(RwImage *image)
    RwInt32 x, y
    masked = False
    RwInt32 width, height, stride

    RWFUNCTION(RWSTRING("_rwImageFindAlphaType"))
    RWASSERT(image)

    width = RwImageGetWidth(image)
    height = RwImageGetHeight(image)
    stride = RwImageGetStride(image)

    match RwImageGetDepth(image):
        case (4):
            case (8):
                # Its a 4 or 8 bit image
                imagePixels = image.cpPixels
                palette = image.palette

                for y in range(0, height):
                    cpInCur = imagePixels

                    for x in range(0, width):
                        if palette[*cpInCur].alpha < 0xf0:
                            masked = True

                            if palette[*cpInCur].alpha > 0xf:
                                # Masked and has an alpha channel
                                RWRETURN(rwIMAGEALPHA_SMOOTH)

                        # Next pixel
                        cpInCur += 1

                    imagePixels += stride
                break
        case (32):
            # Its a 32 bit image
            imagePixels = image.cpPixels

            for y in range(0, height):
                rpInCur = imagePixels

                for x in range(0, width):
                    if rpInCur.alpha != 0xff:
                        masked = True

                        if rpInCur.alpha > 0xf:
                            # Masked and has an alpha channel
                            RWRETURN(rwIMAGEALPHA_SMOOTH)

                    # Next pixel
                    rpInCur += 1

                imagePixels += stride
            break
        case _:
            break

    if masked:
        RWRETURN(rwIMAGEALPHA_MASKED)
    else:
        RWRETURN(rwIMAGEALPHA_OPAQUE)

#
# rwImageFindNearestPaletteColor
#
# Finds nearest color in a palette to a given color
#
# On entry   : Palette to match to
# : Color to match
# : Size of the palette
# On exit    : Palette index of nearest color

RwInt32
_rwImageFindNearestPaletteColor(RwRGBA *palette, RwRGBA *color, RwInt32 palSize)
    RwInt32 nearestColor, nearestError, i

    RWFUNCTION(RWSTRING("_rwImageFindNearestPaletteColor"))
    RWASSERT(palette)
    RWASSERT(color)
    RWASSERT(palSize)

    nearestError = 0x7FFFFFFF
    nearestColor = 0

    for i in range(0, palSize):
        colorError: "RwRGBA" = None
        error: "RwInt32" = None

        # Calculate error, and scale according to importance of RGBA components.
        # Assign a touchy/feely value to the alpha importance.
        colorError.red = color.red - palette.red
        colorError.green = color.green - palette.green
        colorError.blue = color.blue - palette.blue
        colorError.alpha = color.alpha - palette.alpha
        error = (30 * (colorError.red * colorError.red)) +
        (59 * (colorError.green * colorError.green)) +
        (11 * (colorError.blue * colorError.blue)) +
        (50 * (colorError.alpha * colorError.alpha))
        if error < nearestError:
            # Found a new color
            nearestColor = i
            nearestError = error
        palette += 1

    RWRETURN(nearestColor)

#
# rwImageSetFromRaster8888
#
# Fill a 32 bit image from 8888 raster pixels
#
# On entry   : Image (MODIFY)
# : Raster pixel pointer
# : Raster pixel stride
# On exit    : Image pointer on success
RwImage *
_rwImageSetFromRaster8888(RwImage *image, RwUInt8 *rasPixels, RwInt32 rasStride)
    RwInt32 x, y, width, height
    imagePixels: "RwUInt8" = None
    imageStride: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwImageSetFromRaster8888"))
    RWASSERT(image)
    RWASSERT(rasPixels)

    imagePixels = RwImageGetPixels(image)
    imageStride = RwImageGetStride(image)
    width = RwImageGetWidth(image)
    height = RwImageGetHeight(image)

    for y in range(0, height):
        rpOut = imagePixels
        npIn = rasPixels

        for x in range(0, width):
            pixel = (*npIn)

            CONV8888TORGBA(rpOut, pixel)

            rpOut += 1
            npIn += 1

        imagePixels += imageStride
        rasPixels += rasStride

    RWRETURN(image)

#
# rwImageSetFromRaster888
#
# Fill a 32 bit image from 888 raster pixels
#
# On entry   : Image (MODIFY)
# : Raster pixel pointer
# : Raster pixel stride
# On exit    : Image pointer on success
RwImage *
_rwImageSetFromRaster888(RwImage *image, RwUInt8 *rasPixels, RwInt32 rasStride)
    RwInt32 x, y, width, height
    imagePixels: "RwUInt8" = None
    imageStride: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwImageSetFromRaster888"))
    RWASSERT(image)
    RWASSERT(rasPixels)

    imagePixels = RwImageGetPixels(image)
    imageStride = RwImageGetStride(image)
    width = RwImageGetWidth(image)
    height = RwImageGetHeight(image)

    for y in range(0, height):
        rpOut = imagePixels
        npIn = rasPixels

        for x in range(0, width):
            pixel = (*npIn)

            CONV888TORGBA(rpOut, pixel)

            rpOut += 1
            npIn += 1

        imagePixels += imageStride
        rasPixels += rasStride

    RWRETURN(image)

#
# rwImageSetFromRaster4444
#
# Fill a 32 bit image from 4444 raster pixels
#
# On entry   : Image (MODIFY)
# : Raster pixel pointer
# : Raster pixel stride
# On exit    : Image pointer on success
RwImage *
_rwImageSetFromRaster4444(RwImage *image, RwUInt8 *rasPixels, RwInt32 rasStride)
    RwInt32 x, y, width, height
    imagePixels: "RwUInt8" = None
    imageStride: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwImageSetFromRaster4444"))
    RWASSERT(image)
    RWASSERT(rasPixels)

    imagePixels = RwImageGetPixels(image)
    imageStride = RwImageGetStride(image)
    width = RwImageGetWidth(image)
    height = RwImageGetHeight(image)

    for y in range(0, height):
        rpOut = imagePixels
        npIn = rasPixels

        for x in range(0, width):
            pixel = (*npIn)

            CONV8888TORGBA(rpOut, pixel)

            rpOut += 1
            npIn += 1

        imagePixels += imageStride
        rasPixels += rasStride

    RWRETURN(image)

#
# rwImageSetFromRaster1555
#
# Fill a 32 bit image from 1555 raster pixels
#
# On entry   : Image (MODIFY)
# : Raster pixel pointer
# : Raster pixel stride
# On exit    : Image pointer on success
RwImage *
_rwImageSetFromRaster1555(RwImage *image, RwUInt8 *rasPixels, RwInt32 rasStride)
    RwInt32 x, y, width, height
    imagePixels: "RwUInt8" = None
    imageStride: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwImageSetFromRaster1555"))
    RWASSERT(image)
    RWASSERT(rasPixels)

    imagePixels = RwImageGetPixels(image)
    imageStride = RwImageGetStride(image)
    width = RwImageGetWidth(image)
    height = RwImageGetHeight(image)

    for y in range(0, height):
        rpOut = imagePixels
        npIn = rasPixels

        for x in range(0, width):
            pixel = (*npIn)

            CONV1555TORGBA(rpOut, pixel)

            rpOut += 1
            npIn += 1

        imagePixels += imageStride
        rasPixels += rasStride

    RWRETURN(image)

#
# rwImageSetFromRaster565
#
# Fill a 32 bit image from 565 raster pixels
#
# On entry   : Image (MODIFY)
# : Raster pixel pointer
# : Raster pixel stride
# On exit    : Image pointer on success
RwImage *
_rwImageSetFromRaster565(RwImage *image, RwUInt8 *rasPixels, RwInt32 rasStride)
    RwInt32 x, y, width, height
    imagePixels: "RwUInt8" = None
    imageStride: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwImageSetFromRaster565"))
    RWASSERT(image)
    RWASSERT(rasPixels)

    imagePixels = RwImageGetPixels(image)
    imageStride = RwImageGetStride(image)
    width = RwImageGetWidth(image)
    height = RwImageGetHeight(image)

    for y in range(0, height):
        rpOut = imagePixels
        npIn = rasPixels

        for x in range(0, width):
            pixel = (*npIn)

            CONV565TORGBA(rpOut, pixel)

            rpOut += 1
            npIn += 1

        imagePixels += imageStride
        rasPixels += rasStride

    RWRETURN(image)

#
# rwMipmapRasterSetFromImage8888
#
# Set a mipmapped 8888 raster level from an image
#
# On entry   : Raster pixel pointer
# : Raster pixel stride
# : Image
# : Mipmap level (0->n)
# On exit    : TRUE on success
RwBool
_rwMipmapRasterSetFromImage8888(RwUInt8 *rasPixels, RwInt32 rasStride, RwImage *image, RwInt32 level)
    getMipmapTexel: "mipmapPixFn" = None
    imagePixels: "RwUInt8" = None
    RwInt32 targetHeight, targetWidth, x, y, xStep, yStep

    RWFUNCTION(RWSTRING("_rwMipmapRasterSetFromImage8888"))
    RWASSERT(rasPixels)
    RWASSERT(image)

    getMipmapTexel = mipmapPixFns[RwImageGetDepth(image)-1]
    imagePixels = RwImageGetPixels(image)
    targetHeight = RwImageGetHeight(image) >> level
    targetWidth = RwImageGetWidth(image) >> level
    yStep = RwImageGetStride(image) << level
    xStep = 1 << level

    # Convert it
    for y in range(0, targetHeight):
        inCur = imagePixels
        outCur = rasPixels

        for x in range(0, targetWidth):
            colOut: "RwRGBA" = None

            getMipmapTexel(colOut, inCur, image, level)

            (*outCur) = CONVRGBATO8888(colOut)

            inCur += xStep
            outCur += 1

        imagePixels += yStep
        rasPixels += rasStride

    RWRETURN(True)

#
# rwMipmapRasterSetFromImage888
#
# Set a mipmapped 888 raster level from an image
#
# On entry   : Raster pixel pointer
# : Raster pixel stride
# : Image
# : Mipmap level (0->n)
# On exit    : TRUE on success
RwBool
_rwMipmapRasterSetFromImage888(RwUInt8 *rasPixels, RwInt32 rasStride, RwImage *image, RwInt32 level)
    getMipmapTexel: "mipmapPixFn" = None
    imagePixels: "RwUInt8" = None
    RwInt32 targetHeight, targetWidth, x, y, xStep, yStep

    RWFUNCTION(RWSTRING("_rwMipmapRasterSetFromImage888"))
    RWASSERT(rasPixels)
    RWASSERT(image)

    getMipmapTexel = mipmapPixFns[RwImageGetDepth(image)-1]
    imagePixels = RwImageGetPixels(image)
    targetHeight = RwImageGetHeight(image) >> level
    targetWidth = RwImageGetWidth(image) >> level
    yStep = RwImageGetStride(image) << level
    xStep = 1 << level

    # Convert it
    for y in range(0, targetHeight):
        inCur = imagePixels
        outCur = rasPixels

        for x in range(0, targetWidth):
            colOut: "RwRGBA" = None

            getMipmapTexel(colOut, inCur, image, level)

            (*outCur) = CONVRGBATO888(colOut)

            inCur += xStep
            outCur += 1

        imagePixels += yStep
        rasPixels += rasStride

    RWRETURN(True)

#
# rwMipmapRasterSetFromImage4444
#
# Set a mipmapped 4444 raster level from an image
#
# On entry   : Raster pixel pointer
# : Raster pixel stride
# : Image
# : Mipmap level (0->n)
# On exit    : TRUE on success
RwBool
_rwMipmapRasterSetFromImage4444(RwUInt8 *rasPixels, RwInt32 rasStride, RwImage *image, RwInt32 level)
    getMipmapTexel: "mipmapPixFn" = None
    imagePixels: "RwUInt8" = None
    RwInt32 targetHeight, targetWidth, x, y, xStep, yStep

    RWFUNCTION(RWSTRING("_rwMipmapRasterSetFromImage4444"))
    RWASSERT(rasPixels)
    RWASSERT(image)

    getMipmapTexel = mipmapPixFns[RwImageGetDepth(image)-1]
    imagePixels = RwImageGetPixels(image)
    targetHeight = RwImageGetHeight(image) >> level
    targetWidth = RwImageGetWidth(image) >> level
    yStep = RwImageGetStride(image) << level
    xStep = 1 << level

    # Convert it
    for y in range(0, targetHeight):
        inCur = imagePixels
        outCur = rasPixels

        for x in range(0, targetWidth):
            colOut: "RwRGBA" = None

            getMipmapTexel(colOut, inCur, image, level)

            (*outCur) = CONVRGBATO4444(colOut)

            inCur += xStep
            outCur += 1

        imagePixels += yStep
        rasPixels += rasStride

    RWRETURN(True)

#
# rwMipmapRasterSetFromImage1555
#
# Set a mipmapped 1555 raster level from an image
#
# On entry   : Raster pixel pointer
# : Raster pixel stride
# : Image
# : Mipmap level (0->n)
# On exit    : TRUE on success
RwBool
_rwMipmapRasterSetFromImage1555(RwUInt8 *rasPixels, RwInt32 rasStride, RwImage *image, RwInt32 level)
    getMipmapTexel: "mipmapPixFn" = None
    imagePixels: "RwUInt8" = None
    RwInt32 targetHeight, targetWidth, x, y, xStep, yStep

    RWFUNCTION(RWSTRING("_rwMipmapRasterSetFromImage1555"))
    RWASSERT(rasPixels)
    RWASSERT(image)

    getMipmapTexel = mipmapPixFns[RwImageGetDepth(image)-1]
    imagePixels = RwImageGetPixels(image)
    targetHeight = RwImageGetHeight(image) >> level
    targetWidth = RwImageGetWidth(image) >> level
    yStep = RwImageGetStride(image) << level
    xStep = 1 << level

    # Convert it
    for y in range(0, targetHeight):
        inCur = imagePixels
        outCur = rasPixels

        for x in range(0, targetWidth):
            colOut: "RwRGBA" = None

            getMipmapTexel(colOut, inCur, image, level)

            (*outCur) = CONVRGBATO1555(colOut)

            inCur += xStep
            outCur += 1

        imagePixels += yStep
        rasPixels += rasStride

    RWRETURN(True)

#
# rwMipmapRasterSetFromImage565
#
# Set a mipmapped 565 raster level from an image
#
# On entry   : Raster pixel pointer
# : Raster pixel stride
# : Image
# : Mipmap level (0->n)
# On exit    : TRUE on success
RwBool
_rwMipmapRasterSetFromImage565(RwUInt8 *rasPixels, RwInt32 rasStride, RwImage *image, RwInt32 level)
    getMipmapTexel: "mipmapPixFn" = None
    imagePixels: "RwUInt8" = None
    RwInt32 targetHeight, targetWidth, x, y, xStep, yStep

    RWFUNCTION(RWSTRING("_rwMipmapRasterSetFromImage565"))
    RWASSERT(rasPixels)
    RWASSERT(image)

    getMipmapTexel = mipmapPixFns[RwImageGetDepth(image)-1]
    imagePixels = RwImageGetPixels(image)
    targetHeight = RwImageGetHeight(image) >> level
    targetWidth = RwImageGetWidth(image) >> level
    yStep = RwImageGetStride(image) << level
    xStep = 1 << level

    # Convert it
    for y in range(0, targetHeight):
        inCur = imagePixels
        outCur = rasPixels

        for x in range(0, targetWidth):
            colOut: "RwRGBA" = None

            getMipmapTexel(colOut, inCur, image, level)

            (*outCur) = CONVRGBATO565(colOut)

            inCur += xStep
            outCur += 1

        imagePixels += yStep
        rasPixels += rasStride

    RWRETURN(True)

#
# rwRasterSetFromImage8888
#
# Set a non mipmapped 8888 raster from an image
#
# On entry   : Raster pixel pointer
# : Raster pixel stride
# : Image
# On exit    : TRUE on success
RwBool
_rwRasterSetFromImage8888(RwUInt8 *rasPixels, RwInt32 rasStride, RwImage *image)
    RwInt32 x, y, width, height
    imagePixels: "RwUInt8" = None
    imageStride: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwRasterSetFromImage8888"))
    RWASSERT(rasPixels)
    RWASSERT(image)

    width = RwImageGetWidth(image)
    height = RwImageGetHeight(image)
    imagePixels = RwImageGetPixels(image)
    imageStride = RwImageGetStride(image)

    match image.depth:
        case 4:
            case 8:
                # Its a 4 or 8 bit image
                palette = image.palette

                for y in range(0, height):
                    npOut = rasPixels

                    for x in range(0, width):
                        rpIn = &palette[imagePixels[x]]

                        (*npOut) = CONVRGBATO8888(rpIn)

                        # Next pixel
                        npOut += 1

                    rasPixels += rasStride
                    imagePixels += imageStride

                break
        case 32:
            # Its a 32 bit image
            for y in range(0, height):
                rpIn = imagePixels
                npOut = rasPixels

                for x in range(0, width):
                    (*npOut) = CONVRGBATO8888(rpIn)

                    # Next pixel
                    npOut += 1
                    rpIn += 1

                rasPixels += rasStride
                imagePixels += imageStride

            break
        case _:
            # Unrecognised image depth
            RWRETURN(False)

    RWRETURN(True)

#
# rwRasterSetFromImage888
#
# Set a non mipmapped 888 raster from an image
#
# On entry   : Raster pixel pointer
# : Raster pixel stride
# : Image
# On exit    : TRUE on success
RwBool
_rwRasterSetFromImage888(RwUInt8 *rasPixels, RwInt32 rasStride, RwImage *image)
    RwInt32 x, y, width, height
    imagePixels: "RwUInt8" = None
    imageStride: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwRasterSetFromImage888"))
    RWASSERT(rasPixels)
    RWASSERT(image)

    width = RwImageGetWidth(image)
    height = RwImageGetHeight(image)
    imagePixels = RwImageGetPixels(image)
    imageStride = RwImageGetStride(image)

    match image.depth:
        case 4:
            case 8:
                # Its a 4 or 8 bit image
                palette = image.palette

                for y in range(0, height):
                    npOut = rasPixels

                    for x in range(0, width):
                        rpIn = &palette[imagePixels[x]]

                        (*npOut) = CONVRGBATO888(rpIn)

                        # Next pixel
                        npOut += 1

                    rasPixels += rasStride
                    imagePixels += imageStride

                break
        case 32:
            # Its a 32 bit image
            for y in range(0, height):
                rpIn = imagePixels
                npOut = rasPixels

                for x in range(0, width):
                    (*npOut) = CONVRGBATO888(rpIn)

                    # Next pixel
                    npOut += 1
                    rpIn += 1

                rasPixels += rasStride
                imagePixels += imageStride

            break
        case _:
            # Unrecognised image depth
            RWRETURN(False)

    RWRETURN(True)

#
# rwRasterSetFromImage4444
#
# Set a non mipmapped 4444 raster from an image
#
# On entry   : Raster pixel pointer
# : Raster pixel stride
# : Image
# On exit    : TRUE on success
RwBool
_rwRasterSetFromImage4444(RwUInt8 *rasPixels, RwInt32 rasStride, RwImage *image)
    RwInt32 x, y, width, height
    imagePixels: "RwUInt8" = None
    imageStride: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwRasterSetFromImage4444"))
    RWASSERT(rasPixels)
    RWASSERT(image)

    width = RwImageGetWidth(image)
    height = RwImageGetHeight(image)
    imagePixels = RwImageGetPixels(image)
    imageStride = RwImageGetStride(image)

    match image.depth:
        case 4:
            case 8:
                # Its a 4 or 8 bit image
                palette = image.palette

                for y in range(0, height):
                    npOut = rasPixels

                    for x in range(0, width):
                        rpIn = &palette[imagePixels[x]]

                        (*npOut) = CONVRGBATO4444(rpIn)

                        # Next pixel
                        npOut += 1

                    rasPixels += rasStride
                    imagePixels += imageStride

                break
        case 32:
            # Its a 32 bit image
            for y in range(0, height):
                rpIn = imagePixels
                npOut = rasPixels

                for x in range(0, width):
                    (*npOut) = CONVRGBATO4444(rpIn)

                    # Next pixel
                    npOut += 1
                    rpIn += 1

                rasPixels += rasStride
                imagePixels += imageStride

            break
        case _:
            # Unrecognised image depth
            RWRETURN(False)

    RWRETURN(True)

#
# rwRasterSetFromImage1555
#
# Set a non mipmapped 1555 raster from an image
#
# On entry   : Raster pixel pointer
# : Raster pixel stride
# : Image
# On exit    : TRUE on success
RwBool
_rwRasterSetFromImage1555(RwUInt8 *rasPixels, RwInt32 rasStride, RwImage *image)
    RwInt32 x, y, width, height
    imagePixels: "RwUInt8" = None
    imageStride: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwRasterSetFromImage1555"))
    RWASSERT(rasPixels)
    RWASSERT(image)

    width = RwImageGetWidth(image)
    height = RwImageGetHeight(image)
    imagePixels = RwImageGetPixels(image)
    imageStride = RwImageGetStride(image)

    match image.depth:
        case 4:
            case 8:
                # Its a 4 or 8 bit image
                palette = image.palette

                for y in range(0, height):
                    npOut = rasPixels

                    for x in range(0, width):
                        rpIn = &palette[imagePixels[x]]

                        (*npOut) = CONVRGBATO1555(rpIn)

                        # Next pixel
                        npOut += 1

                    rasPixels += rasStride
                    imagePixels += imageStride

                break
        case 32:
            # Its a 32 bit image
            for y in range(0, height):
                rpIn = imagePixels
                npOut = rasPixels

                for x in range(0, width):
                    (*npOut) = CONVRGBATO1555(rpIn)

                    # Next pixel
                    npOut += 1
                    rpIn += 1

                rasPixels += rasStride
                imagePixels += imageStride

            break
        case _:
            # Unrecognised image depth
            RWRETURN(False)

    RWRETURN(True)

#
# rwRasterSetFromImage565
#
# Set a non mipmapped 565 raster from an image
#
# On entry   : Raster pixel pointer
# : Raster pixel stride
# : Image
# On exit    : TRUE on success
RwBool
_rwRasterSetFromImage565(RwUInt8 *rasPixels, RwInt32 rasStride, RwImage *image)
    RwInt32 x, y, width, height
    imagePixels: "RwUInt8" = None
    imageStride: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwRasterSetFromImage565"))
    RWASSERT(rasPixels)
    RWASSERT(image)

    width = RwImageGetWidth(image)
    height = RwImageGetHeight(image)
    imagePixels = RwImageGetPixels(image)
    imageStride = RwImageGetStride(image)

    match image.depth:
        case 4:
            case 8:
                # Its a 4 or 8 bit image
                palette = image.palette

                for y in range(0, height):
                    npOut = rasPixels

                    for x in range(0, width):
                        rpIn = &palette[imagePixels[x]]

                        (*npOut) = CONVRGBATO565(rpIn)

                        # Next pixel
                        npOut += 1

                    rasPixels += rasStride
                    imagePixels += imageStride

                break
        case 32:
            # Its a 32 bit image
            for y in range(0, height):
                rpIn = imagePixels
                npOut = rasPixels

                for x in range(0, width):
                    (*npOut) = CONVRGBATO565(rpIn)

                    # Next pixel
                    npOut += 1
                    rpIn += 1

                rasPixels += rasStride
                imagePixels += imageStride

            break
        case _:
            # Unrecognised image depth
            RWRETURN(False)

    RWRETURN(True)
