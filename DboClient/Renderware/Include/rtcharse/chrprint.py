# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtcharse/chrprint.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtcharse/chrprint.c` (725 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Simple monochrome mono spaced font.
#
# Copyright (c) 1998 Criterion Software Ltd.

#
# Includes

import stdlib  # surely this is on PyPI
import math  # surely this is on PyPI
import string  # surely this is on PyPI
from rpplugin import *  # noqa: F403 (it is fine)

import rpdbgerr  # surely this is on PyPI
import rwcore  # surely this is on PyPI
import rtcharse  # surely this is on PyPI

from chrprint import *  # noqa: F403 (it is fine)

_rtgBuffer = [ False,
None,
0,
None,
None

RwInt32: "static" = None
def CharsetProcessString(string, length, charSet, x, y, vertices, indices, indexOffset, hideSpaces):
    space = RWSTRING(" ")
    RwInt32 chHeight, chWidth
    camera: "RwCamera" = None
    dest: "RwRaster" = None
    RwInt32 rasHeight, rasWidth
    RwReal yScale, xScale
    RwRect rectQuad, rectUV
    desc: "RtCharsetDesc" = None
    RwUInt32 i, j, index, numDrawnChars
    RwReal nearScreenZ, recipCamZ

    # #if !defined(OPENGL_DRVMODEL_H)  (preprocessor? i barely know her)
    fOffsetU: "RwReal" = None
    fOffsetV: "RwReal" = None
    # #endif /* !defined(OPENGL_DRVMODEL_H) */

    RWFUNCTION(RWSTRING("CharsetProcessString"))
    RWASSERT(None != string)
    RWASSERT(length > 0)
    RWASSERT(None != charSet)
    RWASSERT(None != vertices)
    RWASSERT(None != indices)

    GETCHARSETBITS(desc, rasHeight); /* rasHeight used as a temporary */

    chHeight = RwRasterGetHeight(charSet)
    chWidth = RwRasterGetWidth(charSet)
    yScale = 1 / (chHeight)
    xScale = 1 / (chWidth)

    # #if !defined(OPENGL_DRVMODEL_H)
    fOffsetU = ( 1.0 / (chWidth ) ) / 2.0
    fOffsetV = ( 1.0 / (chHeight) ) / 2.0
    # #endif /* !defined(OPENGL_DRVMODEL_H) */

    camera = RwCameraGetCurrentCamera()
    RWASSERT(None != camera)
    dest = RwCameraGetRaster(camera)
    RWASSERT(None != dest)

    rasHeight = RwRasterGetHeight(dest)
    rasWidth = RwRasterGetWidth(dest)

    nearScreenZ = RwIm2DGetNearScreenZ()
    recipCamZ = (RwReal) 1 / RwCameraGetNearClipPlane(camera)

    if hideSpaces == False:
        # Terminal NULL zero never gets drawn anyway
        space[0] = 0

    numDrawnChars = 0

    for i in range(0, length):
        if string[i] != space[0]:
            rectQuad.x = x + ( desc.width ) * i
            rectQuad.y = y
            # Note that I'm using w and h as xMax and yMax, not width_internal and height_internal
            rectQuad.w = rectQuad.x + desc.width
            rectQuad.h = y + desc.height

            # Clip the character
            if (rectQuad.y < rasHeight) and (rectQuad.h > 0) and (rectQuad.x < rasWidth) and (rectQuad.w > 0):
                index = (string[i] - BASE)

                rectUV.y = index / desc.tilewidth
                rectUV.x = index - rectUV.y * desc.tilewidth
                rectUV.x *= desc.width_internal
                rectUV.y *= desc.height_internal

                # Note that I'm using w and h as xMax and yMax, not width_internal and height_internal
                rectUV.w = rectUV.x + desc.width
                rectUV.h = rectUV.y + desc.height

                if rectQuad.y < 0:
                    rectUV.y = rectUV.y - rectQuad.y
                    rectQuad.y = 0
                if rectQuad.h > (rasHeight - 1):
                    rectUV.h =
                    rectUV.y + ((rasHeight - 1) - rectQuad.y)
                    rectQuad.h = rasHeight - 1
                if rectQuad.x < 0:
                    rectUV.x = rectUV.x - rectQuad.x
                    rectQuad.x = 0
                if rectQuad.w > (rasWidth - 1):
                    rectUV.w = rectUV.x + ((rasWidth - 1) - rectQuad.x)
                    rectQuad.w = rasWidth - 1

                # OpenGL does not require the offset
                # #if defined(OPENGL_DRVMODEL_H)
                RwIm2DVertexSetU(&(vertices[numDrawnChars * 4 + 0]), xScale * (rectUV.x), 1)
                RwIm2DVertexSetV(&(vertices[numDrawnChars * 4 + 0]), yScale * (rectUV.y), 1)
                RwIm2DVertexSetU(&(vertices[numDrawnChars * 4 + 1]), xScale * (rectUV.x), 1)
                RwIm2DVertexSetV(&(vertices[numDrawnChars * 4 + 1]), yScale * (rectUV.h), 1)
                RwIm2DVertexSetU(&(vertices[numDrawnChars * 4 + 2]), xScale * (rectUV.w), 1)
                RwIm2DVertexSetV(&(vertices[numDrawnChars * 4 + 2]), yScale * (rectUV.h), 1)
                RwIm2DVertexSetU(&(vertices[numDrawnChars * 4 + 3]), xScale * (rectUV.w), 1)
                RwIm2DVertexSetV(&(vertices[numDrawnChars * 4 + 3]), yScale * (rectUV.y), 1)
                # #else/* defined(OPENGL_DRVMODEL_H) */
                RwIm2DVertexSetU(&(vertices[numDrawnChars * 4 + 0]), xScale * (rectUV.x) + fOffsetU, 1)
                RwIm2DVertexSetV(&(vertices[numDrawnChars * 4 + 0]), yScale * (rectUV.y) + fOffsetV, 1)
                RwIm2DVertexSetU(&(vertices[numDrawnChars * 4 + 1]), xScale * (rectUV.x) + fOffsetU, 1)
                RwIm2DVertexSetV(&(vertices[numDrawnChars * 4 + 1]), yScale * (rectUV.h) + fOffsetV, 1)
                RwIm2DVertexSetU(&(vertices[numDrawnChars * 4 + 2]), xScale * (rectUV.w) + fOffsetU, 1)
                RwIm2DVertexSetV(&(vertices[numDrawnChars * 4 + 2]), yScale * (rectUV.h) + fOffsetV, 1)
                RwIm2DVertexSetU(&(vertices[numDrawnChars * 4 + 3]), xScale * (rectUV.w) + fOffsetU, 1)
                RwIm2DVertexSetV(&(vertices[numDrawnChars * 4 + 3]), yScale * (rectUV.y) + fOffsetV, 1)
                # #endif /* defined(OPENGL_DRVMODEL_H) */

                RwIm2DVertexSetScreenX(& (vertices [numDrawnChars * 4 + 0]), (rectQuad.x))
                RwIm2DVertexSetScreenY(& (vertices [numDrawnChars * 4 + 0]), (rectQuad.y))
                RwIm2DVertexSetScreenX(& (vertices [numDrawnChars * 4 + 1]), (rectQuad.x))
                RwIm2DVertexSetScreenY(& (vertices [numDrawnChars * 4 + 1]), (rectQuad.h))
                RwIm2DVertexSetScreenX(& (vertices [numDrawnChars * 4 + 2]), (rectQuad.w))
                RwIm2DVertexSetScreenY(& (vertices [numDrawnChars * 4 + 2]), (rectQuad.h))
                RwIm2DVertexSetScreenX(& (vertices [numDrawnChars * 4 + 3]), (rectQuad.w))
                RwIm2DVertexSetScreenY(& (vertices [numDrawnChars * 4 + 3]), (rectQuad.y))

                # Set constant characteristics
                for j in range(0, 4):
                    RwIm2DVertexSetRecipCameraZ(& (vertices [numDrawnChars * 4 + j]), recipCamZ)
                    RwIm2DVertexSetScreenZ(& (vertices [numDrawnChars * 4 + j]), nearScreenZ)
                    RwIm2DVertexSetIntRGBA(& (vertices [numDrawnChars * 4 + j]), 255, 255, 255, 255)

                indices[numDrawnChars * 6 + 0] = (RwImVertexIndex)
                (indexOffset + numDrawnChars * 4 + 0)
                indices[numDrawnChars * 6 + 1] = (RwImVertexIndex)
                (indexOffset + numDrawnChars * 4 + 1)
                indices[numDrawnChars * 6 + 2] = (RwImVertexIndex)
                (indexOffset + numDrawnChars * 4 + 2)
                indices[numDrawnChars * 6 + 3] = (RwImVertexIndex)
                (indexOffset + numDrawnChars * 4 + 0)
                indices[numDrawnChars * 6 + 4] = (RwImVertexIndex)
                (indexOffset + numDrawnChars * 4 + 2)
                indices[numDrawnChars * 6 + 5] = (RwImVertexIndex)
                (indexOffset + numDrawnChars * 4 + 3)

                numDrawnChars += 1

    RWRETURN(numDrawnChars)

# #ifdef RTCHARSE_SUBRASTERS

static RtCharset *
def CharsetPrintSubRaster(charSet, string, x, y):
    result = None
    RwRaster *const target = RwRasterCreate(0, 0, 0, 0)

    RWFUNCTION(RWSTRING("CharsetPrintSubRaster"))

    if target:
        desc: "RtCharsetDesc" = None
        i: "RwInt32" = None
        const RtGlyphRow *charBitsIn __RWUNUSED__ =
        GETCHARSETBITS(desc, i)

        # We can cast from (RtCharset *) to (RwRaster *)
        # because they are the same thing
        RwRaster *const source = charSet
        rRect: "RwRect" = None
        ch: "RwInt32" = None
        index: "RwInt32" = None

        rRect.w = desc.width_internal
        rRect.h = desc.height_internal

        while True:  # was: for(ch = *string++; ch; ch = *string++)  TODO(snake): figure out what this loop does
            index = ch - BASE
            rRect.y = index / desc.tilewidth
            rRect.x = index - rRect.y * desc.tilewidth

            rRect.x *= desc.width_internal
            RWASSERT(rRect.x >= 0)
            RWASSERT((rRect.x + rRect.w) <= RwRasterGetWidth(source))

            rRect.y *= desc.height_internal
            RWASSERT(rRect.y >= 0)
            RWASSERT((rRect.y + rRect.h) <= RwRasterGetHeight(source))

            RwRasterSubRaster(target, source, rRect)
            RwRasterRender(target, x, y)

            x += desc.width_internal

        RwRasterDestroy(target)

        result = charSet

    RWRETURN(result)

# #endif /* RTCHARSE_SUBRASTERS */

# #if (!defined(RTCHARSE_SUBRASTERS))
static RtCharset *
def CharsetPrintNoSubRaster(charSet, string, x, y):
    result: "RtCharset" = None
    vertices: "RwIm2DVertex" = None
    indices: "RwImVertexIndex" = None
    RwBool zTestEnable, zWriteEnable
    RwInt32 srcBlend, dstBlend
    txtRaster: "RwRaster" = None
    txtFilter: "RwInt32" = None
    cullMode: "RwCullMode" = None

    numChars = strlen(string)
    numDrawn: "RwInt32" = None

    # Try rendering with Im2D quads instead dude, way quickah

    RWFUNCTION(RWSTRING("CharsetPrintNoSubRaster"))

    if numChars <= 0:
        RWRETURN(charSet)

    vertices =
    RwMalloc(4 * numChars * len(RwIm2DVertex), rwID_CHARSEPLUGIN | rwMEMHINTDUR_FUNCTION)
    indices =
    RwMalloc(6 * numChars * len(RwImVertexIndex), rwID_CHARSEPLUGIN | rwMEMHINTDUR_FUNCTION)

    if not vertices or not indices:
        i: "RwUInt32" = None

        if vertices:
            RwFree(vertices)
        if indices:
            RwFree(indices)
        i = 4 * numChars * len(RwIm2DVertex) +
        6 * numChars * len(RwImVertexIndex)
        RWERROR((E_RW_NOMEM, i))
        RWRETURN(None)

    result = charSet

    numDrawn = CharsetProcessString(string, numChars, charSet, x, y, vertices, indices, (RwImVertexIndex) 0, False)
    if numDrawn <= 0:
        RwFree(indices)
        RwFree(vertices)

        RWRETURN(None)

    RwRenderStateGet(rwRENDERSTATEZTESTENABLE, (void *) zTestEnable)
    RwRenderStateGet(rwRENDERSTATEZWRITEENABLE, (void *) zWriteEnable)

    RwRenderStateGet(rwRENDERSTATESRCBLEND, (void *) srcBlend)
    RwRenderStateGet(rwRENDERSTATEDESTBLEND, (void *) dstBlend)

    RwRenderStateGet(rwRENDERSTATETEXTURERASTER, (void *) txtRaster)
    RwRenderStateGet(rwRENDERSTATETEXTUREFILTER, (void *) txtFilter)

    RwRenderStateGet(rwRENDERSTATECULLMODE, (void *) cullMode)

    # Set appropriate renderstates - ignore the ZBuffer completely
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

    RwRenderStateSet(rwRENDERSTATETEXTUREFILTER, rwFILTERNEAREST)
    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, charSet)
    # Make sure rasters of any format are going to work transparency-wise
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)

    RwIm2DRenderIndexedPrimitive(rwPRIMTYPETRILIST, vertices, 4 * numDrawn, indices, 6 * numDrawn)

    # Reset to standard renderstates
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, zTestEnable)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, zWriteEnable)

    RwRenderStateSet(rwRENDERSTATESRCBLEND, srcBlend)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, dstBlend)

    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, txtRaster)
    RwRenderStateSet(rwRENDERSTATETEXTUREFILTER, txtFilter)

    RwRenderStateSet(rwRENDERSTATECULLMODE, cullMode)

    RwFree(indices)
    RwFree(vertices)

    RWRETURN(result)
# #endif /* (!defined(RTCHARSE_SUBRASTERS)) */

# Public functions
# ****************

#
# \ingroup rtcharset
# \ref RtCharsetBufferFlush is used to display all previously
# buffered strings
#
# \ref RtCharsetPrintBuffered is used to buffer up strings for
# display.
#
# is called automatically when the buffer is filled or when the charset
# in use is changed.
#
# \ref RtCharsetOpen must be called before this function is used. Also,
# the include file rtcharse.h and the library file rtcharse.lib are
# required to use this function.
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RtCharsetPrintBuffered
# \see RtCharsetOpen
# \see RtCharsetClose
# \see RtCharsetCreate
# \see RtCharsetDestroy
# \see RtCharsetGetDesc
# \see RtCharsetSetColors
# \see RwCameraBeginUpdate
# \see RwCameraEndUpdate
#
RwBool
def RtCharsetBufferFlush():
    RWAPIFUNCTION(RWSTRING("RtCharsetBufferFlush"))
    RWASSERT(_rtgBuffer.initialised != False)

    if _rtgBuffer.numChars > 0:
        RwBool zTestEnable, zWriteEnable
        RwInt32 srcBlend, dstBlend
        txtRaster: "RwRaster" = None
        txtFilter: "RwInt32" = None
        cullMode: "RwCullMode" = None

        RWASSERT(None != _rtgBuffer.charSet)

        RwRenderStateGet(rwRENDERSTATEZTESTENABLE, (void *) zTestEnable)
        RwRenderStateGet(rwRENDERSTATEZWRITEENABLE, (void *) zWriteEnable)

        RwRenderStateGet(rwRENDERSTATESRCBLEND, (void *) srcBlend)
        RwRenderStateGet(rwRENDERSTATEDESTBLEND, (void *) dstBlend)

        RwRenderStateGet(rwRENDERSTATETEXTURERASTER, (void *) txtRaster)
        RwRenderStateGet(rwRENDERSTATETEXTUREFILTER, (void *) txtFilter)

        RwRenderStateGet(rwRENDERSTATECULLMODE, (void *) cullMode)

        # Set appropriate renderstates - ignore the ZBuffer completely

        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)

        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

        RwRenderStateSet(rwRENDERSTATETEXTUREFILTER, rwFILTERNEAREST)
        RwRenderStateSet(rwRENDERSTATETEXTURERASTER, _rtgBuffer.charSet)
        # Make sure rasters of any format are going to work transparency-wise

        RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

        RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)

        RwIm2DRenderIndexedPrimitive(rwPRIMTYPETRILIST, _rtgBuffer.vertices, 4 * _rtgBuffer.numChars, _rtgBuffer.indices, 6 * _rtgBuffer.numChars)

        # Reset to standard renderstates

        RwRenderStateSet(rwRENDERSTATEZTESTENABLE, zTestEnable)
        RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, zWriteEnable)

        RwRenderStateSet(rwRENDERSTATESRCBLEND, srcBlend)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, dstBlend)

        RwRenderStateSet(rwRENDERSTATETEXTURERASTER, txtRaster)
        RwRenderStateSet(rwRENDERSTATETEXTUREFILTER, txtFilter)

        RwRenderStateSet(rwRENDERSTATECULLMODE, cullMode)

    _rtgBuffer.numChars = 0

    _rtgBuffer.charSet = None

    RWRETURN(True)

#
# \ingroup rtcharset
# \ref RtCharsetPrintBuffered is used to buffer a string to
# be printed.
#
# This function is similar to \ref RtCharsetPrint and takes the same
# set of parameters. The difference is that this function buffers a
# string for display later. If several strings are buffered before
# display then the speed of display will be quicker overall (the
# difference between displaying one buffer for a screen and
# displaying each word or even character at a time is huge).
#
# To display strings after buffering them, call
# \ref RtCharsetBufferFlush.
#
# \ref RtCharsetOpen must be called before this function is used. Also,
# the include file rtcharse.h and the library file rtcharse.lib are
# required to use this function.
#
# \param charSet  Pointer to the raster character set.
# \param string  Pointer to a string containing the characters to buffer.
# \param x  A RwInt32 value equal to the x-coordinate.
# \param y  A RwInt32 value equal to the y-coordinate.
# \param hideSpaces  A RwBool specifying whether to hide spaces or not (TRUE = yes)
#
# \return Returns a pointer to the raster character set if successful
# or NULL if there is an error.
#
# \see RtCharsetBufferFlush
# \see RtCharsetOpen
# \see RtCharsetClose
# \see RtCharsetCreate
# \see RtCharsetDestroy
# \see RtCharsetGetDesc
# \see RtCharsetSetColors
# \see RwCameraBeginUpdate
# \see RwCameraEndUpdate
#
RtCharset *
def RtCharsetPrintBuffered(charSet, string, x, y, hideSpaces):
    result = None
    numChars = rwstrlen(string)

    RWAPIFUNCTION(RWSTRING("RtCharsetPrintBuffered"))
    RWASSERT(charSet)
    RWASSERT(string)
    RWASSERT(_rtgBuffer.initialised != False)

    if numChars:
        length: "RwUInt32" = None
        desc: "RtCharsetDesc" = None
        temp: "RwInt32" = None

        GETCHARSETBITS(desc, temp)

        if (None != _rtgBuffer.charSet) and (charSet != _rtgBuffer.charSet):
            RtCharsetBufferFlush()
        _rtgBuffer.charSet = charSet

        length = strlen(string)
        while length > 0:
            if length >= BUFFERNUMCHARS - _rtgBuffer.numChars:
                length = BUFFERNUMCHARS - _rtgBuffer.numChars
                _rtgBuffer.numChars +=
                CharsetProcessString(string, length, charSet, x, y, &(_rtgBuffer. vertices[4 * _rtgBuffer. numChars]), &(_rtgBuffer. indices[6 * _rtgBuffer. numChars]), (4 * _rtgBuffer. numChars), hideSpaces)
                RtCharsetBufferFlush()
                # Flush clear _rtgBuffer.charSet but we ain't finished!
                _rtgBuffer.charSet = charSet
                x += length * desc.width
                string += length
                length = strlen(string)
            else:
                _rtgBuffer.numChars +=
                CharsetProcessString(string, length, charSet, x, y, &(_rtgBuffer. vertices[4 * _rtgBuffer. numChars]), &(_rtgBuffer. indices[6 * _rtgBuffer. numChars]), (4 * _rtgBuffer. numChars), hideSpaces)
                length = 0

        if _rtgBuffer.numChars <= 0:
            # Maybe everything was clipped... so, avoid
            # a flush next time due to charSet changing
            _rtgBuffer.charSet = None

        result = charSet

    RWRETURN(result)

#
# \ingroup rtcharset
# \ref RtCharsetPrint is used to display the text in the given
# string on the current raster using the specified character set. The
# top-left position of the string is specified by the x- and y-coordinates
# on the current raster.
#
# The width_internal and height_internal of a character (obtained by using the API function
# \ref RtCharsetGetDesc) may be used in conjunction with the string length
# to determine precise text positioning if required.
#
# Please note: \ref RtCharsetPrint now uses immediate mode triangles to
# keep the speed up. It is no longer required to wrap calls to this
# function between \ref RwRasterPushContext and \ref RwRasterPopContext
# functions. Instead, calls to \ref RtCharsetPrint should be placed between
# \ref RwCameraBeginUpdate and \ref RwCameraEndUpdate calls.
#
# The include file rtcharse.h and the library file rtcharse.lib are
# required to use this function.
#
# \param charSet  Pointer to the raster character set.
# \param string  Pointer to a string containing the characters to print.
# \param x  A RwInt32 value equal to the x-coordinate.
# \param y  A RwInt32 value equal to the y-coordinate.
#
# \return Returns a pointer to the raster character set if successful
# or NULL if there is an error.
#
# \see RtCharsetOpen
# \see RtCharsetClose
# \see RtCharsetPrintBuffered
# \see RtCharsetBufferFlush
# \see RtCharsetCreate
# \see RtCharsetDestroy
# \see RtCharsetGetDesc
# \see RtCharsetSetColors
# \see RwCameraBeginUpdate
# \see RwCameraEndUpdate
#
RtCharset *
def RtCharsetPrint(charSet, string, x, y):
    result = None

    RWAPIFUNCTION(RWSTRING("RtCharsetPrint"))
    RWASSERT(charSet)
    RWASSERT(string)

    # #ifdef RTCHARSE_SUBRASTERS

    result = CharsetPrintSubRaster(charSet, string, x, y)
    # #else /* RTCHARSE_SUBRASTERS */

    result = CharsetPrintNoSubRaster(charSet, string, x, y)
    # #endif /* RTCHARSE_SUBRASTERS */

    RWRETURN(result)
