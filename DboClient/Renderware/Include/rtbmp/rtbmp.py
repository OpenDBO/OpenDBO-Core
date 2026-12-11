# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtbmp/rtbmp.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtbmp/rtbmp.c` (1074 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     rtbmp.c
#
# Abstract : Read BMP files in as RwImages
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
# \ingroup rtbmp
# \page rtbmpoverview RtBMP Toolkit Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rtbmp.h
# \li \b Libraries: rwcore, rtbmp
# \li \b Plugin \b attachments: None
#
# \subsection bmpoverview Overview
# The RtBMP toolkit provides reading and writing functions for the
# BMP image format.
#
# BMP stands for Bitmap, and is a standard Microsoft Windows image format.
# Supports paletted, 24 bit RGB color, and greyscale images. This format
# does not support alpha channels.
#
# 20/03/03: Added support for loading 32 bit RGB color BMPs, it's unclear
# whether these are valid in the BMP format without extended Bitmap headers
# specifying bit masks. However adding support was a trivial case of fixing
# the hard coded 3 byte per pixel scanline malloc which also has the benefit
# of reducing memory overhead for 4 and 8 bit Bitmap reading
#

#
# Includes

import string.h_.__needed_for_memcpy___memset__.  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

# Image handling
from rtbmp import *  # noqa: F403 (it is fine)


#
# Local Types

# BMP file  header format -------------------------------------------
RwBmpHeader = struct RwBmpHeader
@dataclass  # was a struct
class RwBmpHeader:
    self.caDummy = [None] * 2  # was RwUInt8[2]
    self.nFileSize: "RwInt32" = None
    self.nResv1: "RwInt16" = None
    self.nResv2: "RwInt16" = None
    self.nOffset: "RwInt32" = None

    self.nHeadSize: "RwInt32" = None
    self.width: "RwInt32" = None
    self.height: "RwInt32" = None
    self.nPlanes: "RwInt16" = None
    self.nBitsPixel: "RwInt16" = None

    self.nCompress: "RwInt32" = None
    self.nSize: "RwInt32" = None
    self.nPixMeterX: "RwInt32" = None
    self.nPixMeterY: "RwInt32" = None
    self.nColsUsed: "RwInt32" = None
    self.nImportantCols: "RwInt32" = None

#
# Local (Static) Prototypes

#
# Local Defines

# Magic definitions
rwBMPMAGIC = 0x00004d42
rwBMPMAGICMASK = 0x0000ffff

# Helper definitions
rwPutUInt8 = lambda stream, v_int: None
MACRO_START \
{ \
v = (v_int); \
\
RwStreamWrite(stream, v, len(v)); \
\
MACRO_STOP

rwPutUInt16 = lambda stream, v_int: None
MACRO_START \
{ \
v = (v_int); \
\
RwStreamWriteInt16(stream, (const RwInt16 *)&v, len(v)); \
\
MACRO_STOP

rwPutUInt32 = lambda stream, v_int: None
MACRO_START \
{ \
v = (v_int); \
\
RwStreamWriteInt32(stream, (const RwInt32 *)&v, len(v)); \
\
MACRO_STOP

# Get numbers in little endian [intel] format

CHAROFF = lambda p, off: ((p) + (off))

# #ifdef rwLITTLEENDIAN  (preprocessor? i barely know her)

# We can just pull from memory
RWRWINT32GETLITTLE = lambda p, off: (*(CHAROFF(p, off)))
RWRWINT16GETLITTLE = lambda p, off: (*(CHAROFF(p, off)))

# #else /* rwLITTLEENDIAN */

# We have to shuffle the bits
RWRWINT32GETLITTLE = lambda p, off: None
((((*CHAROFF(p, off)))) | \ (((*CHAROFF(p, off+1))) << 8) | \ (((*CHAROFF(p, off+2))) << 16) | \ (((*CHAROFF(p, off+3))) << 24))

RWRWINT16GETLITTLE = lambda p, off: None
((((*CHAROFF(p, off)))) | \ (((*CHAROFF(p, off+1))) << 8))

# #endif /* rwLITTLEENDIAN */


# BMPImageSetSpan helper definition
GENSWITCHKEY = lambda srcDepth, destDepth: (((srcDepth) << 8) | (destDepth))

#
# Globals (across program)

#
# Local (static) Globals

#
# Utility Functions

#
#
# BMP output


RwUInt32: "static" = None
def BMPLenRGBTable(bpp):
    RWFUNCTION(RWSTRING("BMPLenRGBTable"))

    if bpp <= 8:
        RWRETURN((1<<bpp) * 4)
    else:
        RWRETURN(0)

# return the offset to the BMP image bits
RwUInt32: "static" = None
def BMPOffBits(bpp):
    result: "RwUInt32" = None

    RWFUNCTION(RWSTRING("BMPOffBits"))

    result = 14 + /* header */
    40 + /* info */
    BMPLenRGBTable(bpp)

    RWRETURN(result)

#
# length, in bytes, of a line of the image
#
# Evidently each row is padded on the right as needed to make it a
# multiple of 4 bytes long.  This appears to be true of both
# OS/2 and Windows BMP files.
RwUInt32: "static" = None
def BMPLenLine(bpp, w):
    RWFUNCTION(RWSTRING("BMPLenLine"))

    RWRETURN((((w * bpp) + 31) & -32) >> 3)

# return the number of bytes used to store the image bits
RwUInt32: "static" = None
def BMPLenBits(bpp, w, h):
    RWFUNCTION(RWSTRING("BMPLenBits"))

    RWRETURN(h * BMPLenLine(bpp, w))

# return the size of the BMP file in bytes
RwUInt32: "static" = None
def BMPLenFile(bpp, image):
    result: "RwUInt32" = None

    RWFUNCTION(RWSTRING("BMPLenFile"))

    result = BMPOffBits(bpp) +
    BMPLenBits(bpp, RwImageGetWidth(image), RwImageGetHeight(image))

    RWRETURN(result)

#
# BMP writing

#
# returns the number of bytes written.
RwInt32: "static" = None
def BMPWriteFileHeader(stream, bpp, image):
    RWFUNCTION(RWSTRING("BMPWriteFileHeader"))

    rwPutUInt8(stream, 'B')
    rwPutUInt8(stream, 'M')

    # cbSize
    rwPutUInt32(stream, BMPLenFile(bpp, image))

    # xHotSpot
    rwPutUInt16(stream, 0)

    # yHotSpot
    rwPutUInt16(stream, 0)

    # offBits
    rwPutUInt32(stream, BMPOffBits(bpp))

    RWRETURN(14)

#
# returns the number of bytes written.
RwInt32: "static" = None
def BMPWriteInfoHeader(stream, bpp, image):
    cbFix: "RwInt32" = None

    RWFUNCTION(RWSTRING("BMPWriteInfoHeader"))

    cbFix = 40
    rwPutUInt32(stream, cbFix)

    # cx
    rwPutUInt32(stream, RwImageGetWidth(image))
    # cy
    rwPutUInt32(stream, RwImageGetHeight(image))
    # cPlanes
    rwPutUInt16(stream, 1)
    # cBitCount
    rwPutUInt16(stream, bpp)

    #
    # We've written 16 bytes so far, need to write 24 more
    # for the required total of 40.
    rwPutUInt32(stream, 0)
    rwPutUInt32(stream, 0)
    rwPutUInt32(stream, 0)
    rwPutUInt32(stream, 0)

    if bpp <= 8:
        pal = RwImageGetPalette(image)
        col = [None] * 4  # was RwUInt8[4]
        x: "RwInt32" = None

        rwPutUInt32(stream, 1<<bpp)
        rwPutUInt32(stream, 1<<bpp)
        for x in range(0, 1<<bpp):
            col[0] = pal[x].blue
            col[1] = pal[x].green
            col[2] = pal[x].red
            col[3] = 255
            RwStreamWrite(stream, col, len(col))
            cbFix += len(col)
    else:
        rwPutUInt32(stream, 0)
        rwPutUInt32(stream, 0)

    RWRETURN(cbFix)

#
# returns the number of bytes written.
RwInt32: "static" = None
def BMPWriteRow(stream, image, y, bpp, packed):
    nbyte = 0
    x: "RwInt32" = None

    RWFUNCTION(RWSTRING("BMPWriteRow"))

    # Write into the array, then write whole array
    if bpp == 4:
        pixel = (RwImageGetPixels(image) + y * RwImageGetStride(image))

        while True:  # was: for(x=0; x<RwImageGetWidth(image); x+=2)  TODO(snake): figure out what this loop does
            packed[x>>1] = pixel[x]<<4 | pixel[x+1]
        nbyte += RwImageGetWidth(image) >> 1
    else:
        if bpp == 8:
            pixel = (RwImageGetPixels(image) + y * RwImageGetStride(image))

            memcpy(packed, pixel, RwImageGetWidth(image))
            nbyte += RwImageGetWidth(image)
    else:
        pixel = (RwImageGetPixels(image) + y * RwImageGetStride(image))
        for x in range(0, RwImageGetWidth(image)):
            packed[x*3+2] = pixel[x].red
            packed[x*3+1] = pixel[x].green
            packed[x*3+0] = pixel[x].blue
        nbyte += RwImageGetWidth(image) * 3

    RwStreamWrite(stream, packed, nbyte)

    #
    # Make sure we write a multiple of 4 bytes.
    while nbyte & 3:
        rwPutUInt8(stream, 0)
        nbyte += 1

    RWRETURN(nbyte)

#
# returns the number of bytes written, or -1 on error.
RwInt32: "static" = None
def BMPWriteBits(stream, bpp, image):
    nbyte = 0
    y: "RwInt32" = None
    packed: "RwUInt8" = None

    RWFUNCTION(RWSTRING("BMPWriteBits"))

    # Try to malloc an array of pixels for the row
    packed = RwMalloc(len(RwUInt8) * 3 * RwImageGetWidth(image), rwMEMHINTDUR_FUNCTION)

    # The picture is stored bottom line first, top line last
    while True:  # was: for(y = RwImageGetHeight(image) - 1; y >= 0; y--)  TODO(snake): figure out what this loop does
        nbyte += BMPWriteRow(stream, image, y, bpp, packed)

    # Free the array
    RwFree(packed)

    RWRETURN(nbyte)

#
# Write a BMP file of the given category.
#
# Note that we must have 'colors' in order to know exactly how many
# colors are in the R, G, B, arrays.  Entries beyond those in the
# arrays are undefined.
void: "static" = None
def BMPEncode(stream, image):
    bpp: "RwUInt32" = None
    nbyte = 0

    RWFUNCTION(RWSTRING("BMPEncode"))

    # what depth to write?
    bpp = 24
    if RwImageGetPalette(image):
        bpp = RwImageGetDepth(image)

    nbyte += BMPWriteFileHeader(stream, bpp, image)
    nbyte += BMPWriteInfoHeader(stream, bpp, image)
    nbyte += BMPWriteBits(stream, bpp, image)

    if nbyte != BMPLenFile(bpp, image):
        RWMESSAGE((RWSTRING("error - BMPEncode")))

    RWRETURNVOID()

#
# BMPImageSetSpan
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
def BMPImageSetSpan(image, y, cpSpan, depth, bRGB):
    cCur: "RwUInt8" = None
    shift: "RwInt32" = None
    rpPal = image.palette
    i = image.width
    j: "RwInt32" = None
    switchKey: "RwUInt32" = None
    cpDestin: "RwUInt8" = None
    rpDestin: "RwRGBA" = None

    RWFUNCTION(RWSTRING("BMPImageSetSpan"))
    RWASSERT(image)
    RWASSERT(cpSpan)

    cpDestin = (image.cpPixels + (image.stride * y))
    rpDestin = cpDestin

    switchKey = GENSWITCHKEY(depth, RwImageGetDepth(image))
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
# \ingroup rtbmp
# \ref RtBMPImageRead is used to read a BMP file to create an RwImage.
#
# The file name can either be absolute or relative to the directory the
# application is running from.  The image search path is not used to find
# image files and no gamma correction is applied to the image as it is read.
#
# \param imageName Pointer to the filename of the BMP file to read.
#
# \return Returns an image on success, or NULL on failure.
#
# \see RtBMPImageWrite
# \see RwImageRead
# \see RwImageWrite
# \see RwImageRegisterImageFormat
RwImage *
def RtBMPImageRead(imageName):
    stream: "RwStream" = None
    image = None

    RWAPIFUNCTION(RWSTRING("RtBMPImageRead"))
    RWASSERT(imageName)

    stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, imageName)
    if stream:
        image = RtBMPImageReadStream(stream)
        RwStreamClose(stream, None)

        return image

    # Can't find the file
    RWRETURN(None)

def RtBMPImageReadStream(stream) -> "RwImage":
    marker: "RwUInt32" = None
    image: "RwImage" = None
    bhHeader: "RwBmpHeader" = None
    caClutBuffer = [None] * 256 * 4  # was RwUInt8[256 * 4]
    position: "RwInt32" = None
    stride: "RwInt32" = None
    scanLineBuf: "RwUInt8" = None
    RwInt32 nX, y
    size: "RwUInt32" = None
    targetDepth: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RtBMPImageReadStream"))

    # Find out what kind of image we have
    if RwStreamRead(stream, marker, len(marker)) != len(marker):
        RWRETURN(None)

    RwMemNative32(marker, len(marker))

    # Is this a bmp file ?
    if (marker & rwBMPMAGICMASK) != rwBMPMAGIC:
        # Not the right type
        RWRETURN(None)

    # Read the header - halfword address so we can read longs from long boundaries
    if RwStreamRead(stream, caClutBuffer[2], 14) != 14:
        RWRETURN(None)
    position = 18

    bhHeader.nColsUsed = 0

    bhHeader.nOffset = RWRWINT32GETLITTLE(caClutBuffer, 8)
    bhHeader.nHeadSize = RWRWINT32GETLITTLE(caClutBuffer, 12)

    size = bhHeader.nHeadSize - 4
    if RwStreamRead(stream, caClutBuffer[0], size) != size:
        RWRETURN(None)
    position += size

    if bhHeader.nHeadSize == 12:
        bhHeader.width = RWRWINT16GETLITTLE(caClutBuffer, 0)
        bhHeader.height = RWRWINT16GETLITTLE(caClutBuffer, 2)
        bhHeader.nPlanes = RWRWINT16GETLITTLE(caClutBuffer, 4); /* assert planes == 1 */
        bhHeader.nBitsPixel = RWRWINT16GETLITTLE(caClutBuffer, 6)
        bhHeader.nColsUsed = 0
        bhHeader.nCompress = 0
    else:
        bhHeader.width = RWRWINT32GETLITTLE(caClutBuffer, 0)
        bhHeader.height = RWRWINT32GETLITTLE(caClutBuffer, 4)
        bhHeader.nPlanes = RWRWINT16GETLITTLE(caClutBuffer, 8)
        bhHeader.nBitsPixel = RWRWINT16GETLITTLE(caClutBuffer, 10)
        bhHeader.nCompress = RWRWINT32GETLITTLE(caClutBuffer, 12)
        bhHeader.nColsUsed = RWRWINT32GETLITTLE(caClutBuffer, 28)

        # we cannot handle 4 bit RLE
        if bhHeader.nCompress == 2:
            RWERROR((E_RW_INVIMAGEFORMAT))
            RWRETURN(None)

    # Check sanity of of ColsUsed field
    if (bhHeader.nColsUsed <= 0) or (bhHeader.nColsUsed > (1 << bhHeader.nBitsPixel)):
        bhHeader.nColsUsed = (1 << bhHeader.nBitsPixel)
        bhHeader.nImportantCols = bhHeader.nColsUsed

    # Create the image
    match bhHeader.nBitsPixel:
        case (1):
            case (4):
                targetDepth = 4
                break
        case (8):
            targetDepth = 8
            break
        case (15):
            case (16):
                case (24):
                    case (32):
                        case _:
                            targetDepth = 32
                            break

    # Allocate the image
    image = RwImageCreate(bhHeader.width, bhHeader.height, targetDepth)
    if not image:
        RWRETURN(None)

    if not RwImageAllocatePixels(image):
        RwImageDestroy(image)
        RWRETURN(None)

    # Deal with a palette?
    if bhHeader.nBitsPixel <= 8:
        rpPal = RwImageGetPalette(image)

        if bhHeader.nHeadSize == 12:
            # OS/2.1 format
            size = bhHeader.nColsUsed * 3
            if RwStreamRead(stream, caClutBuffer, size) != size:
                RWRETURN(None)
            position += size

            for nX in range(0, bhHeader.nColsUsed):
                rpPal[nX].red = caClutBuffer[nX * 3 + 2]
                rpPal[nX].green = caClutBuffer[nX * 3 + 1]
                rpPal[nX].blue = caClutBuffer[nX * 3 + 0]
                rpPal[nX].alpha = 0xff
        elif bhHeader.nHeadSize == 40:
            # Win3.x format
            size = bhHeader.nColsUsed * 4
            if RwStreamRead(stream, caClutBuffer, size) != size:
                RWRETURN(None)
            position += size

            for nX in range(0, bhHeader.nColsUsed):
                rpPal[nX].red = caClutBuffer[nX * 4 + 2]
                rpPal[nX].green = caClutBuffer[nX * 4 + 1]
                rpPal[nX].blue = caClutBuffer[nX * 4 + 0]
                rpPal[nX].alpha = 0xff
        else:
            # Beats me then
            RWERROR((E_RW_INVIMAGEFORMAT))
            RWRETURN(None)

    # Skip to the raster data itself
    if not RwStreamSkip(stream, bhHeader.nOffset - position):
        RwImageDestroy(image)
        RWRETURN(None)

    stride = (bhHeader.width * bhHeader.nBitsPixel + 7) / 8
    stride = (stride + 3) & -4

    # Allocate a scanline
    scanLineBuf =
    RwMalloc(((bhHeader.width + 7) & -8) * ((bhHeader.nBitsPixel + 7) / 8), rwMEMHINTDUR_FUNCTION)
    if not scanLineBuf:
        RWERROR((E_RW_NOMEM, (((bhHeader.width + 7) & -8) * ((bhHeader.nBitsPixel + 7) / 8))))
        RwImageDestroy(image)
        RWRETURN(None)

    # Read the image
    # Check if 24 or 32 bit non compressed
    if (bhHeader.nCompress == 0) or (bhHeader.nBitsPixel == 24) or (bhHeader.nBitsPixel == 32):
        for y in range(0, bhHeader.height):
            if RwStreamRead(stream, scanLineBuf, stride) != stride:
                RwFree(scanLineBuf)
                RwImageDestroy(image)
                RWRETURN(None)

            BMPImageSetSpan(image, (bhHeader.height - 1) - y, scanLineBuf, bhHeader.nBitsPixel, False)
    else:
        if bhHeader.nCompress == 1:
            for y in range(0, bhHeader.height):
                bEofLine: "RwBool" = None

                # 8-bit RLE
                nX = 0
                bEofLine = False
                while not bEofLine:
                    caValues = [None] * 2  # was RwUInt8[2]

                    size = len(caValues)
                    if RwStreamRead(stream, caValues, size) != size:
                        RwFree(scanLineBuf)
                        RwImageDestroy(image)
                        RWRETURN(None)

                    if caValues[0] != 0:
                        # repeat group - duplicate the byte
                        memset(scanLineBuf[nX], caValues[1], caValues[0])
                        nX += caValues[0]
                    else:
                        if caValues[1] > 2:
                            # literal group
                            size = caValues[1]
                            if RwStreamRead(stream, scanLineBuf[nX], size) != size:
                                RwFree(scanLineBuf)
                                RwImageDestroy(image)
                                RWRETURN(None)
                            nX += caValues[1]

                            if caValues[1] & 1:
                                /* padding byte */
                                size = len(RwUInt8)
                                if RwStreamRead(stream, caValues, size) != size:
                                    RwFree(scanLineBuf)
                                    RwImageDestroy(image)
                                    RWRETURN(None)
                    else:
                        if caValues[1] == 0:
                            # special group - end of line
                            bEofLine = True
                    else:
                        if caValues[1] == 1:
                            # special group - end of image
                            bEofLine = True
                            y = bhHeader.height - 1
                    else:
                        # we cannot handle deltas (type 2)
                        # or any other type
                        RwFree(scanLineBuf)
                        RwImageDestroy(image)
                        RWRETURN(None)

                # Save the data
                BMPImageSetSpan(image, (bhHeader.height - 1) - y, scanLineBuf, bhHeader.nBitsPixel, True)

                # Onto the next line
    else:
        # unknown compression
        RWERROR((E_RW_INVIMAGEFORMAT))
        RwFree(scanLineBuf)
        RwImageDestroy(image)
        RWRETURN(None)

    # No longer need the scan line
    RwFree(scanLineBuf)

    # Loaded the image
    RWRETURN(image)
#
# \ingroup rtbmp
# \ref RtBMPImageWrite is used to write an image as a BMP file.
#
# The image file name can either be absolute or relative to the directory the
# application is running from.
#
# Note that if the image has been gamma corrected using
# \ref RwImageGammaCorrect, the gamma correction is not removed from
# the image before writing it to disk.
#
# \param image Pointer to the image to write
# \param imageName Pointer to the filename of the BMP file to write.
#
# \return Returns an image on success, or NULL on failure.
#
# \see RtBMPImageRead
# \see RwImageRead
# \see RwImageWrite
# \see RwImageRegisterImageFormat
RwImage *
def RtBMPImageWrite(image, imageName):
    stream: "RwStream" = None

    RWAPIFUNCTION(RWSTRING("RtBMPImageWrite"))
    RWASSERT(image)
    RWASSERT(imageName)

    stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMWRITE, imageName)
    if stream:
        # always write WIN format (not OS/2)
        BMPEncode(stream, image)

        RwStreamClose(stream, None)
        RWRETURN(image)

    # Failed to open the stream
    RWRETURN(None)
