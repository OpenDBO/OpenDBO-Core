# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/opengl/baconvgl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/opengl/baconvgl.c` (1056 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : baconvgl.c                                                    *
# *
# Purpose : Converting to and from images to rasters                      *
# *

#
# Includes

# #if defined(WIN32)  (preprocessor? i barely know her)
import windows  # surely this is on PyPI
# #endif /* defined(WIN32) */
import gl.gl  # surely this is on PyPI

from barwtyp import *  # noqa: F403 (it is fine)
from baimage import *  # noqa: F403 (it is fine)
from batextur import *  # noqa: F403 (it is fine)

from baogl import *  # noqa: F403 (it is fine)
from bastdogl import *  # noqa: F403 (it is fine)
from drvfns import *  # noqa: F403 (it is fine)

from barastgl import *  # noqa: F403 (it is fine)


#
# Global prototypes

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

# -------------------------------------------------------------------------
# Function: _rwOpenGLFindMSB
#
# Purpose : Find the bit number of MSB of an integer.
#
# On entry: nInt - RwInt32 as source integer.
#
# On exit : RwInt32 containing the bit number of the MSB of the input.
# -------------------------------------------------------------------------
RwInt32: "static" = None
_rwOpenGLFindMSB( RwInt32 nInt )
    nPos = -1


    RWFUNCTION( RWSTRING( "_rwOpenGLFindMSB" ) )

    while nInt:
        nPos += 1

        nInt >>= 1

    RWRETURN( nPos )


# -------------------------------------------------------------------------
# Function: _rwOpenGLRGBRasterFromPalImage
#
# Purpose : Set an RGB raster's pixels from a paletted image.
#
# On entry: raster - Pointer to RwRaster to set.
#
# image  - Pointer to RwImage to get pixel data from.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool: "static" = None
_rwOpenGLRGBRasterFromPalImage( RwRaster *raster, RwImage *image )
    x: "RwInt32" = None

    y: "RwInt32" = None

    imagePixels: "RwUInt8" = None

    imagePalette: "RwRGBA" = None

    rasterPixels: "RwUInt8" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLRGBRasterFromPalImage" ) )

    RWASSERT( None != raster )
    RWASSERT( None != image )

    imagePixels = image.cpPixels
    imagePalette = image.palette
    rasterPixels = raster.cpPixels

    for y in range(0, image.height):
        imgPixelsCur = imagePixels

        rasPixelsCur = rasterPixels


        for x in range(0, image.width):
            col = imagePalette + (*imgPixelsCur)

            *(rasPixelsCur += 1) = col.red
            *(rasPixelsCur += 1) = col.green
            *(rasPixelsCur += 1) = col.blue

            imgPixelsCur += 1

        imagePixels += image.stride
        rasterPixels += raster.stride

    RWRETURN( True )


# -------------------------------------------------------------------------
# Function: _rwOpenGLRGBARasterFromPalImage
#
# Purpose : Set an RGBA raster's pixels from a paletted image.
#
# On entry: raster - Pointer to RwRaster to set.
#
# image  - Pointer to RwImage to get pixel data from.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool: "static" = None
_rwOpenGLRGBARasterFromPalImage( RwRaster *raster, RwImage *image )
    x: "RwInt32" = None

    y: "RwInt32" = None

    imagePixels: "RwUInt8" = None

    imagePalette: "RwRGBA" = None

    rasterPixels: "RwUInt8" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLRGBARasterFromPalImage" ) )

    RWASSERT( None != raster )
    RWASSERT( None != image )

    imagePixels = image.cpPixels
    imagePalette = image.palette
    rasterPixels = raster.cpPixels

    for y in range(0, image.height):
        imgPixelsCur = imagePixels

        rasPixelsCur = rasterPixels


        for x in range(0, image.width):
            col = imagePalette + (*imgPixelsCur)

            *rasPixelsCur = *col

            rasPixelsCur += 1
            imgPixelsCur += 1

        imagePixels += image.stride
        rasterPixels += raster.stride

    RWRETURN( True )


# -------------------------------------------------------------------------
# Function: _rwOpenGLRGBRasterFromImage32
#
# Purpose : Set an RGB raster's pixels from a 32-bit image.
#
# On entry: raster - Pointer to RwRaster to set.
#
# image  - Pointer to RwImage to get pixel data from.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool: "static" = None
_rwOpenGLRGBRasterFromImage32( RwRaster *raster, RwImage *image )
    x: "RwInt32" = None

    y: "RwInt32" = None

    imagePixels: "RwUInt8" = None

    rasterPixels: "RwUInt8" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLRGBRasterFromImage32" ) )

    RWASSERT( None != raster )
    RWASSERT( None != image )

    imagePixels = image.cpPixels
    rasterPixels = raster.cpPixels

    for y in range(0, image.height):
        col = imagePixels

        rasPixelsCur = rasterPixels


        for x in range(0, image.width):
            *(rasPixelsCur += 1) = col.red
            *(rasPixelsCur += 1) = col.green
            *(rasPixelsCur += 1) = col.blue

            col += 1

        imagePixels += image.stride
        rasterPixels += raster.stride

    RWRETURN( True )


# -------------------------------------------------------------------------
# Function: _rwOpenGLRGBARasterFromImage32
#
# Purpose : Set an RGBA raster's pixels from a 32-bit image.
#
# On entry: raster - Pointer to RwRaster to set.
#
# image  - Pointer to RwImage to get pixel data from.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool: "static" = None
_rwOpenGLRGBARasterFromImage32( RwRaster *raster, RwImage *image )
    x: "RwInt32" = None

    y: "RwInt32" = None

    imagePixels: "RwUInt8" = None

    rasterPixels: "RwUInt8" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLRGBARasterFromImage32" ) )

    RWASSERT( None != raster )
    RWASSERT( None != image )

    imagePixels = image.cpPixels
    rasterPixels = raster.cpPixels

    for y in range(0, image.height):
        col = imagePixels

        rasPixelsCur = rasterPixels


        for x in range(0, image.width):
            *rasPixelsCur = *col

            rasPixelsCur += 1
            col += 1

        imagePixels += image.stride
        rasterPixels += raster.stride

    RWRETURN( True )


# -------------------------------------------------------------------------
# Function: _rwOpenGLRasterSetImage
#
# Purpose : OpenGL specific raster from image.
#
# On entry: raster - Pointer to RwRaster to set.
#
# image - Pointer to RwImage used as source pixel data.
#
# flags - RwInt32 containing 0.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool
_rwOpenGLRasterSetImage( RwRaster *raster, RwImage *image, RwInt32 flags __RWUNUSEDRELEASE__ )
    rasterIsPixelLocked = False

    format: "RwRasterFormat" = None

    topRaster: "RwRaster" = None

    rasterExt: "_rwOpenGLRasterExt" = None

    success = False


    RWFUNCTION( RWSTRING( "_rwOpenGLRasterSetImage" ) )

    RWASSERT( None != raster )
    RWASSERT( None != image )
    RWASSERT( 0 == flags )

    if rwRASTERPIXELLOCKEDWRITE == (raster.privateFlags & rwRASTERPIXELLOCKEDWRITE):
        rasterIsPixelLocked = True
    else:
        if False == RwRasterLock( raster, 0, rwRASTERLOCKWRITE | rwRASTERLOCKNOFETCH ):
            RWRETURN( False )

    format = RwRasterGetFormat( raster )

    # we won't have a paletted raster in OpenGL
    RWASSERT( 0 == (format & (rwRASTERFORMATPAL4 | rwRASTERFORMATPAL8)) )

    # only the top-level parent raster has a valid texture Id
    topRaster = raster
    while topRaster != topRaster.parent:
        topRaster = topRaster.parent

    rasterExt = RASTEREXTFROMRASTER( topRaster )
    RWASSERT( None != rasterExt )

    if (4 == image.depth) or (8 == image.depth):
        match _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(topRaster.cFormat)].clientPixelFormat:
            case GL_RGB:
                success = _rwOpenGLRGBRasterFromPalImage( raster, image )
            break

            case GL_RGBA:
                success = _rwOpenGLRGBARasterFromPalImage( raster, image )
            break

            case _:
                RWERROR( (E_RW_INVRASTERFORMAT) )
            RWRETURN( False )
    else:
        match _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(topRaster.cFormat)].clientPixelFormat:
            case GL_RGB:
                success = _rwOpenGLRGBRasterFromImage32( raster, image )
            break

            case GL_RGBA:
                success = _rwOpenGLRGBARasterFromImage32( raster, image )
            break

            case _:
                RWERROR( (E_RW_INVRASTERFORMAT) )
            RWRETURN( False )

    if False == rasterIsPixelLocked:
        RwRasterUnlock( raster )

    RWRETURN( success )


# -------------------------------------------------------------------------
# Function: _rwOpenGLImageFindFormat
#
# Purpose : Find a raster format suitable for an image.
#
# On entry: image - Pointer to RwImage to find the format of.
#
# On exit : RwRasterFormat containing the suggested raster format.
# -------------------------------------------------------------------------
RwRasterFormat: "static" = None
_rwOpenGLImageFindFormat( RwImage *image )
    depth: "RwInt32" = None

    format: "RwRasterFormat" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLImageFindFormat" ) )

    RWASSERT( None != image )

    depth = RwImageGetDepth(image)

    if (4 == depth) or (8 == depth):
        width = RwImageGetWidth(image)

        height = RwImageGetHeight(image)

        cpIn = image.cpPixels

        rpPal = image.palette

        y: "RwInt32" = None

        paletteHasAlpha: "RwBool" = None


        # first: check palette for transparent colors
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

        if False != paletteHasAlpha:
            for y in range(0, height):
                cpInCur = cpIn
                x: "RwInt32" = None

                for x in range(0, width):
                    # Is there any alpha
                    if 0xFF != rpPal[*cpInCur].alpha:
                        if _rwOpenGLGetEngineColorDepth() > 16:
                            format = rwRASTERFORMAT8888
                        else:
                            format = rwRASTERFORMAT4444

                        RWRETURN(format)

                    # Next pixel
                    cpInCur += 1

                cpIn += RwImageGetStride(image)

        if _rwOpenGLGetEngineColorDepth() > 16:
            format = rwRASTERFORMAT888
        else:
            format = rwRASTERFORMAT555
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
            if _rwOpenGLGetEngineColorDepth() > 16:
                format = rwRASTERFORMAT8888
            else:
                format = rwRASTERFORMAT4444
        elif alphaBits:
            if _rwOpenGLGetEngineColorDepth() > 16:
                format = rwRASTERFORMAT8888
            else:
                format = rwRASTERFORMAT1555
        else:
            if _rwOpenGLGetEngineColorDepth() > 16:
                format = rwRASTERFORMAT888
            else:
                format = rwRASTERFORMAT565

    RWRETURN(format)


# -------------------------------------------------------------------------
# Function: _rwOpenGLImageFindRasterFormat
#
# Purpose : Find a suitable raster format for an image, and fixup any
# raster type
#
# On entry: raster - Pointer to RwRaster to fill out format details for.
#
# image - Pointer to RwImage to find a suitable raster format for.
#
# flags - RwInt32 containing raster creation flags.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool
_rwOpenGLImageFindRasterFormat( RwRaster *raster, RwImage *image, RwInt32 flags )
    format: "RwRasterFormat" = None


    RWFUNCTION( RWSTRING( "_rwOpenGLImageFindRasterFormat" ) )

    RWASSERT( None != raster )
    RWASSERT( None != image )

    # set up some defaults
    raster.width = image.width
    raster.height = image.height
    raster.depth = 0

    # find a suitable format for the image
    format = _rwOpenGLImageFindFormat( image )

    if (0 != raster.width) and (0 != raster.height):
        match flags & rwRASTERTYPEMASK:
            case rwRASTERTYPENORMAL:
                # because normal rasters are in fact textures, we must limit their size
                maxTexSize = _rwOpenGLGetMaxSupportedTextureSize()

                # lets cap it first
                if raster.width > maxTexSize:
                    raster.width = maxTexSize

                if raster.height > maxTexSize:
                    raster.height = maxTexSize

                # find the next _lowest_ resolution which is a power of 2
                raster.width = 1 << _rwOpenGLFindMSB(raster.width)
                raster.height = 1 << _rwOpenGLFindMSB(raster.height)

                # ensure mipmapping is not enabled
                RWASSERT( 0 == (flags & (rwRASTERFORMATMIPMAP | rwRASTERFORMATAUTOMIPMAP)) )
                if 0 != (flags & (rwRASTERFORMATMIPMAP | rwRASTERFORMATAUTOMIPMAP)):
                    # #if defined(RWDEBUG)
                    RWMESSAGE( (RWSTRING( "Normal rasters cannot be mipmapped.")) )
                    # #endif /* defined(RWDEBUG) */

                    RWRETURN( False )
            break

            case rwRASTERTYPEZBUFFER:
                # fall thru
                case rwRASTERTYPECAMERA:
                    pass  # TODO(snake): port the rest of this
                    # ought to have a good format from _rwOpenGLImageFindFormat
            break

            case rwRASTERTYPETEXTURE:
                # fall thru
                case rwRASTERTYPECAMERATEXTURE:
                    maxTexSize = _rwOpenGLGetMaxSupportedTextureSize()


                    # lets cap it first
                    if raster.width > maxTexSize:
                        raster.width = maxTexSize

                    if raster.height > maxTexSize:
                        raster.height = maxTexSize

                    # find the next _lowest_ resolution which is a power of 2
                    raster.width = 1 << _rwOpenGLFindMSB(raster.width)
                    raster.height = 1 << _rwOpenGLFindMSB(raster.height)

                    # use mipmapping if required
                    format |= flags & (rwRASTERFORMATMIPMAP | rwRASTERFORMATAUTOMIPMAP)
            break

            case _:
                RWERROR( (E_RW_INVRASTERFORMAT) )
            RWRETURN( False )

    raster.cType = (flags & rwRASTERTYPEMASK)
    raster.cFlags = (flags & ~rwRASTERTYPEMASK)

    raster.cFormat = (format >> 8)

    raster.depth = _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(raster.cFormat)].colorDepth

    RWRETURN( True )


# -------------------------------------------------------------------------
# Function: _rwOpenGL32ImageFromRGBRaster
#
# Purpose : Set a 32-bit image's pixels from an RGB raster's data.
#
# On entry: image - Pointer to RwImage to set the pixel data for.
#
# raster - Pointer to RwRaster to get the pixel data from.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool: "static" = None
_rwOpenGL32ImageFromRGBRaster( RwImage *image, RwRaster *raster )
    x: "RwInt32" = None

    y: "RwInt32" = None

    imagePixels: "RwUInt8" = None

    rasterPixels: "RwUInt8" = None


    RWFUNCTION( RWSTRING( "_rwOpenGL32ImageFromRGBRaster" ) )

    RWASSERT( None != image )
    RWASSERT( None != raster )

    imagePixels = image.cpPixels
    rasterPixels = raster.cpPixels

    for y in range(0, image.height):
        col = imagePixels

        rasPixelsCur = rasterPixels


        for x in range(0, image.width):
            col.red = *(rasPixelsCur += 1)
            col.green = *(rasPixelsCur += 1)
            col.blue = *(rasPixelsCur += 1)
            col.alpha = 0xFF

            col += 1

        imagePixels += image.stride
        rasterPixels += raster.stride

    RWRETURN( True )


# -------------------------------------------------------------------------
# Function: _rwOpenGL32ImageFromRGBARaster
#
# Purpose : Set a 32-bit image's pixels from an RGBA raster's data.
#
# On entry: image - Pointer to RwImage to set the pixel data for.
#
# raster - Pointer to RwRaster to get the pixel data from.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool: "static" = None
_rwOpenGL32ImageFromRGBARaster( RwImage *image, RwRaster *raster )
    x: "RwInt32" = None

    y: "RwInt32" = None

    imagePixels: "RwUInt8" = None

    rasterPixels: "RwUInt8" = None


    RWFUNCTION( RWSTRING( "_rwOpenGL32ImageFromRGBARaster" ) )

    RWASSERT( None != image )
    RWASSERT( None != raster )

    imagePixels = image.cpPixels
    rasterPixels = raster.cpPixels

    for y in range(0, image.height):
        col = imagePixels

        rasPixelsCur = rasterPixels


        for x in range(0, image.width):
            *col = *rasPixelsCur

            rasPixelsCur += 1
            col += 1

        imagePixels += image.stride
        rasterPixels += raster.stride

    RWRETURN( True )


# -------------------------------------------------------------------------
# Function: _rwOpenGLImageSetRaster
#
# Purpose : Set an image's data from a raster.
#
# On entry: image - Pointer to RwImage whose pixels are to be set.
#
# raster - Pointer to RwRaster containing source pixel data.
#
# flags - Unused RwInt32.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool
_rwOpenGLImageSetRaster( RwImage *image, RwRaster *raster, RwInt32 flags __RWUNUSED__ )
    topRaster: "RwRaster" = None

    rasterExt: "_rwOpenGLRasterExt" = None

    rasterIsPixelLocked = False

    format: "RwRasterFormat" = None

    success = False


    RWFUNCTION( RWSTRING( "_rwOpenGLImageSetRaster" ) )

    RWASSERT( None != image )
    RWASSERT( None != image.cpPixels )
    RWASSERT( None != raster )

    if 32 != image.depth:
        RWERROR( (E_RW_DEVICEERROR, RWSTRING("Conversion to palettized images is not supported")) )

        RWRETURN( False )

    # only the top-level parent raster has a valid texture Id
    topRaster = raster
    while topRaster != topRaster.parent:
        topRaster = topRaster.parent

    rasterExt = RASTEREXTFROMRASTER( topRaster )
    RWASSERT( None != rasterExt )

    if (0 != rasterExt.dxtCompressedType) or (GL_COMPRESSED_RGB_ARB == rasterExt.serverPixelFormat) or (GL_COMPRESSED_RGBA_ARB == rasterExt.serverPixelFormat):
        # #if defined(RWDEBUG)
        RWMESSAGE( (RWSTRING( "Unable to define RwImage pixels from a DXT compressed raster" )) )
        # #endif /* defined(RWDEBUG) */

        RWRETURN( False )

    if rwRASTERPIXELLOCKEDREAD == (raster.privateFlags & rwRASTERPIXELLOCKEDREAD):
        rasterIsPixelLocked = True
    else:
        if False == RwRasterLock( raster, 0, rwRASTERLOCKREAD ):
            RWRETURN( False )

    format = RwRasterGetFormat( raster )

    # we won't have a paletted raster
    RWASSERT( 0 == (format & (rwRASTERFORMATPAL4 | rwRASTERFORMATPAL8)) )

    # only the top-level parent raster has a valid texture Id
    topRaster = raster
    while topRaster != topRaster.parent:
        topRaster = topRaster.parent

    rasterExt = RASTEREXTFROMRASTER( topRaster )
    RWASSERT( None != rasterExt )

    match _rwOpenGLRasterFormatInfo[RASTERCFORMAT2GL(topRaster.cFormat)].clientPixelFormat:
        case GL_RGB:
            success = _rwOpenGL32ImageFromRGBRaster( image, raster )
        break

        case GL_RGBA:
            success = _rwOpenGL32ImageFromRGBARaster( image, raster )
        break

        case _:
            RWERROR( (E_RW_INVRASTERFORMAT) )
        RWRETURN( False )

    if False == rasterIsPixelLocked:
        RwRasterUnlock( raster )

    RWRETURN( success )


# -------------------------------------------------------------------------
# Function: _rwOpenGLRGBToPixel
#
# Purpose : Convert RGBA color to a packed pixel color using a raster format
# as the conversion guide.
#
# On entry: pixelColor - Pointer to RwUInt32 to return the packed pixel color.
#
# RGBAcolor - Pointer to RwRGBA containing the RGBA color to convert.
#
# rasterFormat - RwInt32 containing the raster format.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool
_rwOpenGLRGBToPixel( RwUInt32 *pixelColor, RwRGBA *RGBAcolor, RwInt32 rasterFormat )
    RWFUNCTION( RWSTRING( "_rwOpenGLRGBToPixel" ) )

    RWASSERT( None != pixelColor )
    RWASSERT( None != RGBAcolor )
    RWASSERT( rwRASTERFORMATDEFAULT != (rasterFormat & rwRASTERFORMATPIXELFORMATMASK) )

    # alpha is the most significant byte
    # red is the least significant byte
    match _rwOpenGLRasterFormatInfo[RWPIXELFORMAT2GL(rasterFormat)].clientPixelFormat:
        case GL_RGB:
            *pixelColor = (0xFF << 24) |
        (RGBAcolor.blue << 16) |
        (RGBAcolor.green << 8) |
        (RGBAcolor.red)
        break

        case GL_RGBA:
            *pixelColor = (RGBAcolor.alpha << 24) |
        (RGBAcolor.blue << 16) |
        (RGBAcolor.green << 8) |
        (RGBAcolor.red)
        break

        case _:
            RWERROR( (E_RW_INVRASTERFORMAT) )
        RWRETURN( False )

    RWRETURN( True )


# -------------------------------------------------------------------------
# Function: _rwOpenGLPixelToRGB
#
# Purpose : Convert packed pixel color into a RGBA color using a raster format
# as the conversion guide.
#
# On entry: RGBAcolor - Pointer to RwRGBA containing the RGBA color to return
#
# pixelColor - Pointer to RwUInt32 containing the packed pixel color.
#
# rasterFormat - RwInt32 containing the raster format.
#
# On exit : RwBool, TRUE on success, FALSE otherwise.
# -------------------------------------------------------------------------
RwBool
_rwOpenGLPixelToRGB( RwRGBA *RGBAcolor, RwUInt32 *pixelColor, RwInt32 rasterFormat )
    RWFUNCTION( RWSTRING( "_rwOpenGLPixelToRGB" ) )

    RWASSERT( None != RGBAcolor )
    RWASSERT( None != pixelColor )
    RWASSERT( rwRASTERFORMATDEFAULT != (rasterFormat & rwRASTERFORMATPIXELFORMATMASK) )

    # alpha is the most significant byte
    # red is the least significant byte
    match _rwOpenGLRasterFormatInfo[RWPIXELFORMAT2GL(rasterFormat)].clientPixelFormat:
        case GL_RGB:
            RGBAcolor.alpha = 0xFF
        RGBAcolor.blue = (*pixelColor >> 16) & 0xFF
        RGBAcolor.green = (*pixelColor >> 8) & 0xFF
        RGBAcolor.red = *pixelColor & 0xFF
        break

        case GL_RGBA:
            RGBAcolor.alpha = (*pixelColor >> 24) & 0xFF
        RGBAcolor.blue = (*pixelColor >> 16) & 0xFF
        RGBAcolor.green = (*pixelColor >> 8) & 0xFF
        RGBAcolor.red = (*pixelColor) & 0xFF
        break

        case _:
            RWERROR( (E_RW_INVRASTERFORMAT) )
        RWRETURN( False )

    RWRETURN( True )
