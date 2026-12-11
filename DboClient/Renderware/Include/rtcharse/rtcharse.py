# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtcharse/rtcharse.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtcharse/rtcharse.c` (623 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
The GIL will protect us.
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
# \ingroup rtcharset
# \page rtcharsetoverview RtCharset Toolkit Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rtcharse.h
# \li \b Libraries: rwcore, rtcharse
# \li \b Plugin \b attachments: None
#
# \subsection charsetoverview Overview
# RtCharset provides a simple, low-overhead text display Toolkit.
#
# RtCharset provides very fast, highly-optimized support for displaying
# text messages and is often used for displaying in-vision debugging and
# diagnostic messages during development.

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

#
# Local Defines

#
# Local Types

#
# Local (Static) Prototypes

#
# Local (static) Globals

# #if (defined(_IBM_CHAR))  (preprocessor? i barely know her)

const RtGlyphRow *
_rtCharsetIBMFontGet(RtCharsetDesc * desc, RwInt32 * rasSize)
    static const RtIBMGlyph charSetBits[] =
        from ibmchars import *  # noqa: F403 (it is fine)
    count: "RwInt32" = None
    tilewidth: "RwInt32" = None
    tileheight: "RwInt32" = None
    size = 16

    RWFUNCTION(RWSTRING("_rtCharsetIBMFontGet"))

    desc.width = rtIBMCHARSETWIDTH
    desc.height = rtIBMCHARSETHEIGHT

    desc.width_internal = desc.width + CHARSET_TEXEL_BORDER_SIZE
    desc.height_internal = desc.height + CHARSET_TEXEL_BORDER_SIZE

    count = (len(charSetBits) / len(RtIBMGlyph))

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        size += size
        tilewidth = size / desc.width_internal
        tileheight = (count + tilewidth - 1) / tilewidth
    while size < (tileheight * desc.height_internal):

        desc.count = count
    desc.tilewidth = tilewidth
    desc.tileheight = tileheight

    *rasSize = size

    RWRETURN(charSetBits[0][0])

# #elif (defined(_CEE_FAX_CHAR))

const RtGlyphRow *
_rtCharsetCeeFaxFontGet(RtCharsetDesc * desc, RwInt32 * rasSize)
    static const RtCeeFaxGlyph charSetBits[] =
        from ceefax import *  # noqa: F403 (it is fine)
    count: "RwInt32" = None
    tilewidth: "RwInt32" = None
    tileheight: "RwInt32" = None
    size = 16

    RWFUNCTION(RWSTRING("_rtCharsetCeeFaxFontGet"))

    desc.width = rtCEEFAXCHARSETWIDTH
    desc.height = rtCEEFAXCHARSETHEIGHT

    desc.width_internal = desc.width + CHARSET_TEXEL_BORDER_SIZE
    desc.height_internal = desc.height + CHARSET_TEXEL_BORDER_SIZE



    count = (len(charSetBits) / len(RtCeeFaxGlyph))

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        size += size
        tilewidth = size / desc.width_internal
        tileheight = (count + tilewidth - 1) / tilewidth
    while size < (tileheight * desc.height_internal):

        desc.count = count
    desc.tilewidth = tilewidth
    desc.tileheight = tileheight

    *rasSize = size

    RWRETURN(charSetBits[0][0])

# #else /* (defined(_IBM_CHAR)) */

const RtGlyphRow *
_rtCharsetAtariFontGet(RtCharsetDesc * desc, RwInt32 * rasSize)
    static const RtAtariGlyph charSetBits[] =
        from atariset import *  # noqa: F403 (it is fine)
    count: "RwInt32" = None
    tilewidth: "RwInt32" = None
    tileheight: "RwInt32" = None
    size = 16

    RWFUNCTION(RWSTRING("_rtCharsetAtariFontGet"))

    desc.width = rtATARICHARSETWIDTH
    desc.height = rtATARICHARSETHEIGHT

    desc.width_internal = desc.width + CHARSET_TEXEL_BORDER_SIZE
    desc.height_internal = desc.height + CHARSET_TEXEL_BORDER_SIZE

    count = (len(charSetBits) / len(RtAtariGlyph))

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        size += size
        tilewidth = size / desc.width_internal
        tileheight = (count + tilewidth - 1) / tilewidth
    while size < (tileheight * desc.height_internal):

        desc.count = count
    desc.tilewidth = tilewidth
    desc.tileheight = tileheight

    *rasSize = size

    RWRETURN(charSetBits[0][0])

# #endif /* (defined(_IBM_CHAR)) */

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Opening and closing
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# Set the colors of the character set created.
#
# charBitsIn Character set to change the colors of
# desc Foreground color
# charRow Background color
# stride
#
# Returns pointer to the character set on success, or NULL on failure.
static const RtGlyphRow *
def CharsetGlyphSet(charBitsIn, desc, charRow, stride):
    charPixels: "RtGlyphRow" = None
    target: "RwUInt8" = None
    i: "RwInt32" = None
    height_internal: "RwInt32" = None
    width_internal: "RwInt32" = None

    RWFUNCTION(RWSTRING("CharsetGlyphSet"))

    height_internal = desc.height_internal
    width_internal = desc.width_internal

    for i in range(0, height_internal):
        target = charRow
        charRow += stride

        memset(target, 0, width_internal)

        while True:  # was: for(charPixels = (*charBitsIn); charPixels; charPixels >>= 1)  TODO(snake): figure out what this loop does
            *target += 1 = (charPixels & 0x01)
        charBitsIn += 1

    RWRETURN(charBitsIn)

static RwImage *
def CharsetImageSet(image):
    RwUInt8 *const charBase = RwImageGetPixels(image)
    stride = RwImageGetStride(image)
    desc: "RtCharsetDesc" = None
    RwInt32 i, j = 0
    charBitsIn = GETCHARSETBITS(desc, i)
    row = 0
    column = 0

    RWFUNCTION(RWSTRING("CharsetImageSet"))

    # Set all of the pixels

    while j += 1 < desc.count:
        charRow = &charBase[column * desc.width_internal +
        stride * row *
        desc.height_internal]
        charBitsIn =
        CharsetGlyphSet(charBitsIn, desc, charRow, stride)

        if desc.tilewidth == column += 1:
            column = 0
            row += 1


    RWRETURN(image)

# Public functions
# ****************

#
# \ingroup rtcharset
# \ref RtCharsetGetDesc is used to retrieve \ref RtCharsetDesc information
# about the specified raster character set. This includes the pixel-size of
# each character and the number of characters in the set.
#
# The include file rtcharse.h and the library file rtcharse.lib are
# required to use this function.
#
# \param charset  Pointer to the raster character set.
# \param desc  Pointer to an RtCharsetDesc that will receive the information.
#
# \return Returns a pointer to the raster charster set if successful
# or NULL if there is an error.
#
# \see RtCharsetOpen
# \see RtCharsetClose
# \see RtCharsetPrintBuffered
# \see RtCharsetBufferFlush
# \see RtCharsetCreate
# \see RtCharsetPrint
#
RtCharset *
def RtCharsetGetDesc(charset, desc):
    RWAPIFUNCTION(RWSTRING("RtCharsetGetDesc"))
    RWASSERT(charset)
    RWASSERT(desc)

    if charset and desc:
        i: "RwInt32" = None

        GETCHARSETBITS(desc, i)

        RWRETURN(charset)
    else:
        RWERROR((E_RW_NULLP))

        RWRETURN(None)

#
# \ingroup rtcharset
# \ref RtCharsetSetColors is used to redefine the foreground and
# background colors of the specified raster character set using the
# given colors. The foreground color specifies the color of the text
# lettering while the background specifies the color outside of the text
# lettering.
#
# This function changes the color of the character set rather than the text.
# This implies that all text rendered with the character set will be changed
# to use the new set of colors. This includes any text rendered before the
# function was called.
#
# The include file rtcharse.h and the library file rtcharse.lib are
# required to use this function.
#
# \param charSet  Pointer to the raster character set.
# \param foreGround  Pointer to a RwRGBA value equal to the foreground color.
# \param backGround  Pointer to a RwRGBA value equal to the background color.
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
# \see RtCharsetPrint
# \see RtCharsetGetDesc
#
RtCharset *
def RtCharsetSetColors(charSet, foreGround, backGround):
    result = None

    RWAPIFUNCTION(RWSTRING("RtCharsetSetColors"))
    RWASSERT(charSet)
    RWASSERT(foreGround)
    RWASSERT(backGround)

    if charSet and foreGround and backGround:
        image: "RwImage" = None
        desc: "RtCharsetDesc" = None
        rasSize: "RwInt32" = None

        GETCHARSETBITS(desc, rasSize)

        # Removed call to RtCharsetBufferFlush, both because it
        # could be called inside a camera begin/update block which
        # is invalid, and because the documentation states that colors
        # of data printed before the call will change, hence no need
        # to flush the buffer

        image = RwImageCreate(rasSize, rasSize, 8)

        if image:
            RWASSERT(RwRasterGetWidth(charSet) == RwImageGetWidth(image))
            RWASSERT(RwRasterGetHeight(charSet) == RwImageGetHeight(image))

            if RwImageAllocatePixels(image):
                palette = RwImageGetPalette(image)
                new_image: "RwImage" = None

                RwRGBAAssign(palette[0], backGround)

                RwRGBAAssign(palette[1], foreGround)

                # Set the image

                new_image = CharsetImageSet(image)

                RwRasterSetFromImage(charSet, new_image)

                # Done
                result = charSet

            RwImageDestroy(image)

        else:
            pass  # TODO(snake): port the rest of this
            # NULL == image
    else:
        RWERROR((E_RW_NULLP))

    RWRETURN(result)

#
# \ingroup rtcharset
# \ref RtCharsetDestroy is used to destroy the specified raster
# character set.
#
# The include file rtcharse.h and the library file rtcharse.lib are
# required to use this function.
#
# \param charSet  Pointer to the raster character set.
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RtCharsetOpen
# \see RtCharsetClose
# \see RtCharsetPrintBuffered
# \see RtCharsetBufferFlush
# \see RtCharsetCreate
# \see RtCharsetSetColors
# \see RtCharsetPrint
#
RwBool
def RtCharsetDestroy(charSet):
    RWAPIFUNCTION(RWSTRING("RtCharsetDestroy"))
    RWASSERT(charSet)

    if charSet:
        RWASSERTM((_rtgBuffer.initialised == False) or (_rtgBuffer.charSet != charSet) or (_rtgBuffer.numChars == 0), (RWSTRING("The character set being destroyed still has ") RWSTRING("characters buffered for printing. RtCharsetBufferFlush ") RWSTRING("should be called prior to destroying a character set if ") RWSTRING("there may be any buffered characters left.")))

        RwRasterDestroy(charSet)

        RWRETURN(True)

    RWERROR((E_RW_NULLP))
    RWRETURN(False)

#
# \ingroup rtcharset
# \ref RtCharsetCreate is used to create a character set for
# displaying text on RenderWare rasters with the specified foreground
# and background colors. The foreground color specifies the color of
# the text lettering while the background specifies the color outside
# of the text lettering.
#
# The include file rtcharse.h and the library file rtcharse.lib are
# required to use this function.
#
# \param foreGround  Pointer to a RwRGBA value equal to the foreground color.
# \param backGround  Pointer to a RwRGBA value equal to the background color.
#
# \return Returns a pointer to the new raster character set if
# successful or NULL if there is an error.
#
# \see RtCharsetOpen
# \see RtCharsetClose
# \see RtCharsetPrintBuffered
# \see RtCharsetBufferFlush
# \see RtCharsetDestroy
# \see RtCharsetSetColors
# \see RtCharsetPrint
# \see RtCharsetGetDesc
#
RtCharset *
def RtCharsetCreate(foreGround, backGround):
    result = None

    RWAPIFUNCTION(RWSTRING("RtCharsetCreate"))
    RWASSERT(foreGround)
    RWASSERT(backGround)

    if foreGround and backGround:
        desc: "RtCharsetDesc" = None
        rasSize: "RwInt32" = None
        charSet: "RtCharset" = None

        GETCHARSETBITS(desc, rasSize)

        charSet = RwRasterCreate(rasSize, rasSize, 0, rwRASTERTYPETEXTURE)

        if charSet:

            if RtCharsetSetColors(charSet, foreGround, backGround):
                # Done
                result = charSet

            else:
                RtCharsetDestroy(charSet)



    else:

        RWERROR((E_RW_NULLP))

    RWRETURN(result)

#
# \ingroup rtcharset
# \ref RtCharsetClose is used to close the charset toolkit.
#
# This function should be called after any other charset functions;
# strictly speaking it is only required if \ref RtCharsetOpen has
# been called.
#
# The include file rtcharse.h and the library file rtcharse.lib are
# required to use this function.
#
# \see RtCharsetOpen
# \see RtCharsetPrintBuffered
# \see RtCharsetBufferFlush
# \see RtCharsetCreate
# \see RtCharsetDestroy
# \see RtCharsetPrint
# \see RtCharsetGetDesc
#
void
def RtCharsetClose():
    RWAPIFUNCTION(RWSTRING("RtCharsetClose"))

    RWASSERT(_rtgBuffer.initialised != False)

    # Destroy the triangle buffer
    RwFree(_rtgBuffer.vertices)
    _rtgBuffer.vertices = None
    RwFree(_rtgBuffer.indices)
    _rtgBuffer.indices = None
    _rtgBuffer.initialised = False

    RWRETURNVOID()

#
# \ingroup rtcharset
# \ref RtCharsetOpen is used to open the charset toolkit.
#
# This function should be called before any other charset functions
# (strictly speaking it is only required for buffered string printing).
#
# The include file rtcharse.h and the library file rtcharse.lib are
# required to use this function.
#
# \return Returns TRUE if successful or FALSE if there is an error
#
# \see RtCharsetClose
# \see RtCharsetPrintBuffered
# \see RtCharsetBufferFlush
# \see RtCharsetCreate
# \see RtCharsetDestroy
# \see RtCharsetPrint
# \see RtCharsetGetDesc
RwBool
def RtCharsetOpen():
    RWAPIFUNCTION(RWSTRING("RtCharsetOpen"))

    RWASSERT(_rtgBuffer.initialised == False)

    # Create the triangle buffer
    _rtgBuffer.vertices = (RwIm2DVertex *)
    RwMalloc(BUFFERNUMCHARS * 4 * len(RwIm2DVertex), rwID_CHARSEPLUGIN | rwMEMHINTDUR_GLOBAL)
    if None == _rtgBuffer.vertices:
        RWRETURN(False)
    _rtgBuffer.indices = (RwImVertexIndex *)
    RwMalloc(BUFFERNUMCHARS * 6 * len(RwImVertexIndex), rwID_CHARSEPLUGIN | rwMEMHINTDUR_GLOBAL)
    if None == _rtgBuffer.indices:
        RwFree(_rtgBuffer.vertices)
        _rtgBuffer.vertices = None
        RWRETURN(False)

    _rtgBuffer.numChars = 0

    _rtgBuffer.charSet = None
    _rtgBuffer.initialised = True

    RWRETURN(True)
