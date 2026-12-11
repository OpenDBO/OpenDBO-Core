# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtras/rtras.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtras/rtras.c` (1013 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# \ingroup rtras
# \page rtrasoverview RtRAS Toolkit Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rtras.h
# \li \b Libraries: rwcore, rtras
# \li \b Plugin \b attachments: None
#
# \subsection rasoverview Overview
# The RtRAS toolkit provides reading and writing functions for the
# RAS image format.
#
# Sun Raster is the native bitmap format of the Sun UNIX platforms.
# A simple bitmap format with wide distribution, particularly in the
# UNIX world.
#
# Supports paletted, 32 bit BGR and RGB color, and grayscale images.
# This format does not support alpha channels.
#
# Copyright (c) Criterion Software Limited

#
#
# File :     rtras.c
#
# Abstract : Read RAS files in as RwImages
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

import string.h_.__needed_for_memcpy___memset__.  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

# Image handling
from rtras import *  # noqa: F403 (it is fine)

#
# Local Types

# Sun raster header format -------------------------------------------
RwSunRasterHeader = struct RwSunRasterHeader
@dataclass  # was a struct
class RwSunRasterHeader:
    self.magic: "RwInt32" = None
    self.width: "RwInt32" = None
    self.height: "RwInt32" = None
    self.bitsPerPixel: "RwInt32" = None
    self.imageLength: "RwInt32" = None
    self.type: "RwInt32" = None
    self.mapType: "RwInt32" = None
    self.mapLength: "RwInt32" = None

#
# Local (Static) Prototypes

#
# Local Defines

rwSUNRASTERMAGIC = 0x956aa659

RWBYTESWAPINT32 = lambda int32var: None
{ \
caTmp = [None] * 4  # was RwUInt8[4]
\
cTmp: "RwUInt8" = None
\
\
*caTmp = (int32var); \
cTmp = caTmp[0]
\
caTmp[0] = caTmp[3]
\
caTmp[3] = cTmp
\
\
cTmp = caTmp[1]
\
caTmp[1] = caTmp[2]
\
caTmp[2] = cTmp
\
\
(int32var) = *caTmp; \

RWBYTESWAPINT16 = lambda int16var: None
{ \
caTmp = [None] * 2  # was RwUInt8[2]
\
cTmp: "RwUInt8" = None
\
\
*caTmp = (int16var); \
cTmp = caTmp[0]
\
caTmp[0] = caTmp[1]
\
caTmp[1] = cTmp
\
\
(int16var) = *caTmp; \

# ImageSetRASSpan helper definition
GENSWITCHKEY = lambda srcDepth, destDepth: (((srcDepth) << 8) | (destDepth))

#
# Globals (across program)

#
# Local (static) Globals


#
# Utility Functions

#
# ImageWriteRAS4or8
static RwImage *
def ImageWriteRAS4or8(image, stream, stride):
    i: "RwInt32" = None
    cpCur: "RwUInt8" = None
    unGammaPalette = [None] * 256  # was RwRGBA[256]
    palToWrite: "RwRGBA" = None
    palSize: "RwInt32" = None

    RWFUNCTION(RWSTRING("ImageWriteRAS4or8"))
    RWASSERT(image)
    RWASSERT(stream)
    RWASSERT(stride)

    palSize = (1 << image.depth)

    # 8 bit raster

    # Assume ungammacorrected first
    palToWrite = image.palette
    if image.flags & rwIMAGEGAMMACORRECTED:
        # Write out the palette - ungamma correct it first
        _rwImageGammaUnCorrectArrayOfRGBA(unGammaPalette, image.palette, palSize)
        palToWrite = unGammaPalette

    for i in range(0, palSize):
        if not RwStreamWrite(stream, palToWrite[i].red, len(RwUInt8)):
            RwStreamClose(stream, None)
            RWRETURN(None)
    for i in range(0, palSize):
        if not RwStreamWrite (stream, palToWrite[i].green, len(RwUInt8)):
            RwStreamClose(stream, None)
            RWRETURN(None)
    for i in range(0, palSize):
        if not RwStreamWrite (stream, palToWrite[i].blue, len(RwUInt8)):
            RwStreamClose(stream, None)
            RWRETURN(None)

    # Write the actual data
    cpCur = image.cpPixels

    for i in range(0, image.height):
        if not RwStreamWrite(stream, cpCur, stride):
            RwStreamClose(stream, None)
            RWRETURN(None)

        cpCur += image.stride

    RWRETURN(image)

#
# ImageWriteRAS32
static RwImage *
def ImageWriteRAS32(image, stream, stride):
    RwInt32 i, j
    nExtra = stride % 3

    RWFUNCTION(RWSTRING("ImageWriteRAS32"))
    RWASSERT(image)
    RWASSERT(stream)
    RWASSERT(stride)

    # 32 bit raster

    # Write the actual data
    for i in range(0, image.height):
        caRGB = [None] * 3  # was RwUInt8[3]
        RwRGBA *rpCur =
        (image.cpPixels + (i * image.stride))

        for j in range(0, (stride / 3)):
            if image.flags & rwIMAGEGAMMACORRECTED:
                unGammaPixel: "RwRGBA" = None

                # Gamma correction needed
                _rwImageGammaUnCorrectArrayOfRGBA(unGammaPixel, rpCur[j], 1)
                caRGB[2] = unGammaPixel.red
                caRGB[1] = unGammaPixel.green
                caRGB[0] = unGammaPixel.blue
            else:
                # No ungamma correction needed
                caRGB[2] = rpCur[j].red
                caRGB[1] = rpCur[j].green
                caRGB[0] = rpCur[j].blue

            if not RwStreamWrite(stream, caRGB, 3):
                RwStreamClose(stream, None)
                RWRETURN(None)
        if nExtra:
            if not RwStreamWrite(stream, caRGB, nExtra):
                RwStreamClose(stream, None)
                RWRETURN(None)

    RWRETURN(image)

#
# ImageSetRASSpan
#
# Expands a span into the appropriate format
#
# On entry   : Image
# : Y coord of span
# : Data
# : Depth
# : TRUE if RGB (or GBR)
# On exit    : TRUE on success
RwBool: "static" = None
def ImageSetRASSpan(image, y, cpSpan, depth, bRGB):
    cCur: "RwUInt8" = None
    shift: "RwInt32" = None
    rpPal = image.palette
    i = image.width
    j: "RwInt32" = None
    switchKey: "RwUInt32" = None
    cpDestin: "RwUInt8" = None
    rpDestin: "RwRGBA" = None

    RWFUNCTION(RWSTRING("ImageSetRASSpan"))
    RWASSERT(image)
    RWASSERT(cpSpan)

    cpDestin = (image.cpPixels + (image.stride * y))
    rpDestin = cpDestin

    switchKey = GENSWITCHKEY(depth, image.depth)
    match switchKey:
        case (GENSWITCHKEY(1, 4)):
            /* 1 to 4 bit */
        case (GENSWITCHKEY(1, 8)):
            /* 1 to 8 bit */
            shift = 7
            cCur = *cpSpan += 1

            while i -= 1:
                (*cpDestin) = (cCur >> shift) & 1

                cpDestin += 1
                shift -= 1

                # Run out of bits?
                if shift < 0:
                    shift = 7
                    cCur = *cpSpan += 1

            break
        case (GENSWITCHKEY(4, 4)):
            /* 4 to 4 bit */
        case (GENSWITCHKEY(4, 8)):
            /* 4 to 8 bit */
            shift = 4
            cCur = *cpSpan += 1

            while i -= 1:
                (*cpDestin) = (cCur >> shift) & 0xf

                cpDestin += 1
                shift -= 4

                # Run out of bits?
                if shift < 0:
                    shift = 4
                    cCur = *cpSpan += 1

            break
        case (GENSWITCHKEY(8, 8)):
            /* 8 to 8 bit */
            memcpy(cpDestin, cpSpan, i)
            break
        case (GENSWITCHKEY(1, 32)):
            shift = 7
            cCur = *cpSpan += 1

            while i -= 1:
                (*rpDestin) = rpPal[(cCur >> shift) & 1]

                rpDestin += 1
                shift -= 1

                # Run out of bits?
                if shift < 0:
                    shift = 7
                    cCur = *cpSpan += 1

            break
        case (GENSWITCHKEY(4, 32)):
            shift = 4
            cCur = *cpSpan += 1

            while i -= 1:
                (*rpDestin) = rpPal[(cCur >> shift) & 0xf]

                rpDestin += 1
                shift -= 4

                # Run out of bits?
                if shift < 0:
                    shift = 4
                    cCur = *cpSpan += 1

            break
        case (GENSWITCHKEY(8, 32)):
            while i -= 1:
                *rpDestin += 1 = rpPal[*cpSpan += 1]

            break
        case (GENSWITCHKEY(15, 32)):

            while i -= 1:
                j = *cpSpan

                rpDestin.red = ((j >> 7) & 0xf8)
                rpDestin.green = ((j >> 2) & 0xf8)
                rpDestin.blue = ((j << 3) & 0xf8)
                rpDestin.alpha = (0xff)

                cpSpan += 2
                rpDestin += 1
            break
        case (GENSWITCHKEY(16, 32)):
            while i -= 1:
                j = *cpSpan

                rpDestin.red = ((j >> 8) & 0xf8)
                rpDestin.green = ((j >> 3) & 0xfc)
                rpDestin.blue = ((j << 3) & 0xf8)
                rpDestin.alpha = (0xff)

                cpSpan += 2
                rpDestin += 1
            break
        case (GENSWITCHKEY(24, 32)):
            if bRGB:
                while i -= 1:
                    rpDestin.red = (*(cpSpan += 1))
                    rpDestin.green = (*(cpSpan += 1))
                    rpDestin.blue = (*(cpSpan += 1))
                    rpDestin.alpha = (0xff)

                    rpDestin += 1
            else:
                while i -= 1:
                    rpDestin.blue = (*(cpSpan += 1))
                    rpDestin.green = (*(cpSpan += 1))
                    rpDestin.red = (*(cpSpan += 1))
                    rpDestin.alpha = (0xff)

                    rpDestin += 1

            break
        case (GENSWITCHKEY(32, 32)):
            while i -= 1:
                rpDestin.red = (*cpSpan += 1)
                rpDestin.green = (*cpSpan += 1)
                rpDestin.blue = (*cpSpan += 1)
                rpDestin.alpha = (0xff)

                cpSpan += 1
                rpDestin += 1
            break
        # Unhandled format or conversion
        case _:
            RWERROR((E_RW_INVIMAGEDEPTH))
            RWRETURN(False)

    RWRETURN(True)

#
# \ingroup rtras
# \ref RtRASImageRead is used to read a Sun Raster format from disk.  The
# filename can either be absolute or relative to the directory the application
# is running from.  The image search path is not used to find image files and
# no gamma correction is applied to the image as it is read.
#
# \param imageName  Pointer to the filename of the RAS file to read.
#
# \return Returns an image on success, or NULL on failure.
#
# \see RtRASImageWrite
# \see RwImageRead
# \see RwImageWrite
# \see RwImageRegisterImageFormat
RwImage *
def RtRASImageRead(imageName):
    RWAPIFUNCTION(RWSTRING("RtRASImageRead"))
    RWASSERT(imageName)

        stream: "RwStream" = None

        stream =
        RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, imageName)
        if stream:
            srHeader: "RwSunRasterHeader" = None
            RwInt32 i, j
            image: "RwImage" = None
            nOutDepth: "RwInt32" = None
            bRGB = False
            stride: "RwInt32" = None
            scanLineBuf: "RwUInt8" = None
            size: "RwUInt32" = None

            # Test to make sure it's a RAS file
            if RwStreamRead(stream, srHeader, len(srHeader)) != len(srHeader):
                RwStreamClose(stream, None)
                RWRETURN(None)

            # Warning, Sun raster file is BIGENDIAN so only convert first word
            RwMemNative32(srHeader, len(RwInt32))

            # Is this a sun raster ?
            if srHeader.magic != rwSUNRASTERMAGIC:
                # It's not the right type
                RwStreamClose(stream, None)
                RWRETURN(None)

            # #ifdef rwLITTLEENDIAN  (preprocessor? i barely know her)
            # Make the header little endian
            if True:  # scoped block (python does not have those, so here is an if)
                npData = (RwInt32 *) & srHeader

                while True:  # was: for(i = sizeof(srHeader) / sizeof(RwInt32); i; i--)  TODO(snake): figure out what this loop does
                    RWBYTESWAPINT32((*npData))

                    npData += 1
            # #endif /* rwLITTLEENDIAN */

            # Calculate length if necessary
            if srHeader.imageLength:
                srHeader.imageLength = srHeader.width * srHeader.height

            # Create the image and allocate it
            match srHeader.bitsPerPixel:
                case 1:
                    case 4:
                        nOutDepth = 4
                        break
                case 8:
                    nOutDepth = 8
                    break
                case 24:
                    case 32:
                        nOutDepth = 32
                        break
                case _:
                    RWERROR((E_RW_INVIMAGEFORMAT))
                    RwStreamClose(stream, None)
                    RWRETURN(None)

            # Create the image
            image = RwImageCreate(srHeader.width, srHeader.height, nOutDepth)
            if not image:
                RWRETURN(None)

            # Allocate memory
            if not RwImageAllocatePixels(image):
                RwImageDestroy(image)
                RwStreamClose(stream, None)
                RWRETURN(None)

            # Handle on header start
            if srHeader.mapType and srHeader.mapLength:
                cpClutBuffer: "RwUInt8" = None
                nNext: "RwInt32" = None

                cpClutBuffer = RwMalloc(srHeader.mapLength, rwID_RASIMAGEPLUGIN | rwMEMHINTDUR_FUNCTION)

                if not cpClutBuffer:
                    RWERROR((E_RW_NOMEM, srHeader.mapLength))
                    RwImageFreePixels(image)
                    RwImageDestroy(image)
                    RwStreamClose(stream, None)
                    RWRETURN(None)

                # Read in the palette
                size = srHeader.mapLength
                if RwStreamRead(stream, cpClutBuffer, size) != size:
                    RwImageFreePixels(image)
                    RwImageDestroy(image)
                    RwStreamClose(stream, None)
                    RWRETURN(None)

                # Convert
                match srHeader.mapType:
                    case 1:
                        # Straight RGB palette
                        nNext = srHeader.mapLength / 3
                        for i in range(0, nNext):
                            (image.palette)[i].red =
                            cpClutBuffer[i]
                            (image.palette)[i].green =
                            cpClutBuffer[i + nNext]
                            (image.palette)[i].blue =
                            cpClutBuffer[i + (nNext << 1)]
                            (image.palette)[i].alpha = 0xff
                        break
                    case 2:
                        # Greyscale palette
                        for i in range(0, srHeader.mapLength):
                            (image.palette)[i].red =
                            cpClutBuffer[i]
                            (image.palette)[i].green =
                            cpClutBuffer[i]
                            (image.palette)[i].blue =
                            cpClutBuffer[i]
                            (image.palette)[i].alpha = 0xff
                        break
                    case _:
                        break

                # No longer needed

                RwFree(cpClutBuffer)
            else:
                # Black and white image
                if srHeader.bitsPerPixel == 1:
                    (image.palette)[0].red = 0
                    (image.palette)[0].green = 0
                    (image.palette)[0].blue = 0
                    (image.palette)[0].alpha = 255

                    (image.palette)[1].red = 255
                    (image.palette)[1].green = 255
                    (image.palette)[1].blue = 255
                    (image.palette)[1].alpha = 255

                    srHeader.mapLength = 2
                else:
                    # Greyscale ramp
                    if srHeader.bitsPerPixel == 8:
                        for i in range(0, 256):
                            (image.palette)[i].red = i
                            (image.palette)[i].green = i
                            (image.palette)[i].blue = i
                        srHeader.mapLength = 256

            # Calculate stride
            stride = (srHeader.width * srHeader.bitsPerPixel + 7) / 8
            stride = (stride + 1) & -2

            # Allocate scanline buffer
            scanLineBuf = RwMalloc(stride, rwID_RASIMAGEPLUGIN | rwMEMHINTDUR_FUNCTION)

            if not scanLineBuf:
                RWERROR((E_RW_NOMEM, stride))
                RwImageFreePixels(image)
                RwImageDestroy(image)
                RwStreamClose(stream, None)
                RWRETURN(None)

            match srHeader.type:
                case 3:
                    bRGB = True
                    /* its BGR */
                    # FALLTHROUGH
                case 0:
                    pass  # TODO(snake): port the rest of this
                    # FALLTHROUGH
                case 1:
                    for i in range(0, srHeader.height):
                        if RwStreamRead (stream, scanLineBuf, stride) != stride:
                            RwFree(scanLineBuf)
                            RwImageFreePixels(image)
                            RwImageDestroy(image)
                            RwStreamClose(stream, None)
                            RWRETURN(None)

                        ImageSetRASSpan(image, i, scanLineBuf, srHeader.bitsPerPixel, bRGB)
                    break
                case 2:
                    cPixel: "RwUInt8" = None
                    cpCur: "RwUInt8" = None

                    i = srHeader.height
                    j = stride
                    /* X position */
                    cpCur = scanLineBuf

                    while i:
                        if RwStreamRead(stream, cPixel, 1) != 1:
                            RwFree(scanLineBuf)
                            RwImageFreePixels(image)
                            RwImageDestroy(image)
                            RwStreamClose(stream, None)
                            RWRETURN(None)

                        if cPixel != 0x80:
                            (*cpCur) = cPixel
                            cpCur += 1

                            if j -= 1 <= 0:
                                ImageSetRASSpan(image, i, scanLineBuf, srHeader. bitsPerPixel, bRGB)

                                j = stride
                                /* X position */
                                i -= 1
                        else:
                            cCount: "RwUInt8" = None
                            nCount: "RwInt32" = None

                            if RwStreamRead(stream, cCount, 1) != 1:
                                RwFree(scanLineBuf)
                                RwImageFreePixels(image)
                                RwImageDestroy(image)
                                RwStreamClose(stream, None)
                                RWRETURN(None)

                            if cCount == 0:
                                cPixel = 128
                            else:
                                if RwStreamRead(stream, cPixel, 1) != 1:
                                    RwFree(scanLineBuf)
                                    RwImageFreePixels(image)
                                    RwImageDestroy(image)
                                    RwStreamClose(stream, None)
                                    RWRETURN(None)

                            nCount = cCount

                            while nCount -= 1 >= 0:
                                (*cpCur) = cPixel
                                cpCur += 1

                                if j -= 1 <= 0:
                                    ImageSetRASSpan(image, i, scanLineBuf, srHeader. bitsPerPixel, bRGB)
                                    j = stride
                                    /* X position */
                                    i -= 1

                    break
                case _:
                    RWERROR((E_RW_INVIMAGEFORMAT))
                    RwFree(scanLineBuf)
                    RwImageFreePixels(image)
                    RwImageDestroy(image)
                    RwStreamClose(stream, None)
                    RWRETURN(None)

            # No longer need the scan line
            RwFree(scanLineBuf)

            # Finished with this
            RwStreamClose(stream, None)

            # All done
            RWRETURN(image)

        # Couldn't find the file
        RWRETURN(None)

#
# \ingroup rtras
# \ref RtRASImageWrite is used to write an image as a RAS file.
#
# The image file name can either be absolute or relative to the directory
# the application is running from.
#
# Note that if the image has been gamma corrected using
# \ref RwImageGammaCorrect, the gamma correction is removed from the image
# before writing it to disk. Inverse gamma correction is performed using
# the current gamma correction value.
#
# \param image  Pointer to the image to write.
# \param imageName  Pointer to the filename of the RAS file to read.
#
# \return Returns an image on success, or NULL on failure.
#
# \see RtRASImageRead
# \see RwImageRead
# \see RwImageWrite
# \see RwImageRegisterImageFormat
RwImage *
def RtRASImageWrite(image, imageName):
    RWAPIFUNCTION(RWSTRING("RtRASImageWrite"))
    RWASSERT(image)
    RWASSERT(imageName)

        stream: "RwStream" = None

        stream =
        RwStreamOpen(rwSTREAMFILENAME, rwSTREAMWRITE, imageName)
        if stream:
            srHeader: "RwSunRasterHeader" = None
            stride: "RwInt32" = None
            i: "RwInt32" = None

            match image.depth:
                case 4:
                    case 8:
                        srHeader.bitsPerPixel = image.depth
                        srHeader.mapLength = (1 << image.depth) * 3
                        break
                case 32:
                    srHeader.bitsPerPixel = 24
                    srHeader.mapLength = 0
                    break
                case _:
                    RWERROR((E_RW_INVIMAGEDEPTH))
                    RWRETURN(None)

            # Set up the header
            srHeader.width = image.width
            srHeader.height = image.height
            srHeader.type = 1
            /* No compression not */
            srHeader.mapType = 1
            /* RGB ... */

            # Calculate the stride
            stride = (srHeader.width * srHeader.bitsPerPixel + 7) / 8
            stride = (stride + 1) & -2

            srHeader.imageLength = stride * srHeader.height

            # Put in correct format
            if True:  # scoped block (python does not have those, so here is an if)
                npData = (RwInt32 *) & srHeader

                while True:  # was: for(i = sizeof(srHeader) / sizeof(RwInt32); i; i--)  TODO(snake): figure out what this loop does
                    RWBYTESWAPINT32((*npData))

                    npData += 1

            # Don't flip this around
            srHeader.magic = rwSUNRASTERMAGIC

            # Ready to write
            if not RwStreamWrite (stream, srHeader, len(RwSunRasterHeader)):
                RWRETURN(None)

            # Deal with the data
            match image.depth:
                case 4:
                    case 8:
                        image =
                        ImageWriteRAS4or8(image, stream, stride)
                        break

                case 32:
                    image =
                    ImageWriteRAS32(image, stream, stride)
                    break

            RwStreamClose(stream, None)
            RWRETURN(image)

        # Failed to open the stream
        RWRETURN(None)
