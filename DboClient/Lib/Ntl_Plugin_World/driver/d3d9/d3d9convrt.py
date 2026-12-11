# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/d3d9/d3d9convrt.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/d3d9/d3d9convrt.c` (3012 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D9convrt.c                                                      *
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

from d3d9device import *  # noqa: F403 (it is fine)
from d3d9raster import *  # noqa: F403 (it is fine)
from d3d9convrt import *  # noqa: F403 (it is fine)



#
# Global prototypes

#
# Local Types

# typedef RwUInt32 (*D3D9PixConvertFn)(const RwRGBA *colIn)
# typedef void (*D3D9PixUnconvertFn)(RwRGBA *pixOut, RwUInt32 pixIn)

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
# _rwD3D9FindMSB
#
# On entry   : LONG
# On exit    : Bit number of MSB (-1 if 0)
RwInt32
_rwD3D9FindMSB(RwInt32 num)
    pos = -1

    RWFUNCTION(RWSTRING("_rwD3D9FindMSB"))

    while num:
        pos += 1
        num >>= 1

    RWRETURN(pos)

#
# _rwD3D9CheckRasterSize
#
# On entry   : width and height to check
void
_rwD3D9CheckRasterSize(RwInt32 *width, RwInt32 *height, RwUInt32 rasterFlags)
    RWFUNCTION(RWSTRING("_rwD3D9CheckRasterSize"))

    # Clamp the raster to the max texture size
    if *width > _RwD3D9DeviceCaps.MaxTextureWidth:
        *width = _RwD3D9DeviceCaps.MaxTextureWidth

    if *height > _RwD3D9DeviceCaps.MaxTextureHeight:
        *height = _RwD3D9DeviceCaps.MaxTextureHeight

    if (rasterFlags & rwRASTERTYPEMASK) == rwRASTERTYPENORMAL or (rasterFlags & rwRASTERFORMATMIPMAP) == 0:
        if (_RwD3D9DeviceCaps.TextureCaps & D3DPTEXTURECAPS_POW2) != 0 and (_RwD3D9DeviceCaps.TextureCaps & D3DPTEXTURECAPS_NONPOW2CONDITIONAL) == 0:
            # Make it a power of two (round down)
            *width = 1 << _rwD3D9FindMSB(*width)
            *height = 1 << _rwD3D9FindMSB(*height)
    else:
        if _RwD3D9DeviceCaps.TextureCaps & D3DPTEXTURECAPS_POW2:
            # Make it a power of two (round down)
            *width = 1 << _rwD3D9FindMSB(*width)
            *height = 1 << _rwD3D9FindMSB(*height)

    if _RwD3D9DeviceCaps.TextureCaps & D3DPTEXTURECAPS_SQUAREONLY:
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
# D3D9ConvR8G8B8A8ToR5G5B5
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
def D3D9ConvR8G8B8A8ToR5G5B5(pixIn):
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D9ConvR8G8B8A8ToR5G5B5"))

    pixOut = (0x00000000) | /* Err slam a 0 in here, it ain't used anyway */
    ((pixIn.red << 7) & 0x7C00) |
    ((pixIn.green << 2) & 0x03E0) |
    ((pixIn.blue >> 3) & 0x001F)

    RWRETURN(pixOut)

#
# D3D9ConvR8G8B8A8ToR5G6B5
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
def D3D9ConvR8G8B8A8ToR5G6B5(pixIn):
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D9ConvR8G8B8A8ToR5G6B5"))

    pixOut = ((pixIn.red << 8) & 0xF800) |
    ((pixIn.green << 3) & 0x07E0) |
    (pixIn.blue >> 3)

    RWRETURN(pixOut)

#
# D3D9ConvR8G8B8A8ToA1R5G5B5
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
def D3D9ConvR8G8B8A8ToA1R5G5B5(pixIn):
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D9ConvR8G8B8A8ToA1R5G5B5"))

    pixOut = ((pixIn.alpha << 8) & 0x8000) |
    ((pixIn.red << 7) & 0x7C00) |
    ((pixIn.green << 2) & 0x03E0) |
    (pixIn.blue >> 3)

    RWRETURN(pixOut)

#
# D3D9ConvR8G8B8A8ToA4R4G4B4
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
def D3D9ConvR8G8B8A8ToA4R4G4B4(pixIn):
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D9ConvR8G8B8A8ToA4R4G4B4"))

    pixOut = ((pixIn.alpha << 8) & 0xF000) |
    ((pixIn.red << 4) & 0x0F00) |
    ((pixIn.green) & 0x00F0) |
    (pixIn.blue >> 4)

    RWRETURN(pixOut)

#
# D3D9ConvR8G8B8A8ToA8R3G3B2
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
def D3D9ConvR8G8B8A8ToA8R3G3B2(pixIn):
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D9ConvR8G8B8A8ToA8R3G3B2"))

    pixOut = (pixIn.alpha << 8) |
    ((pixIn.red) & 0xE0) |
    ((pixIn.green >> 3) & 0x1C) |
    (pixIn.blue >> 6)

    RWRETURN(pixOut)

#
# D3D9ConvR8G8B8A8ToR4G4B4
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
def D3D9ConvR8G8B8A8ToR4G4B4(pixIn):
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D9ConvR8G8B8A8ToR4G4B4"))

    pixOut = 0xF000 |
    ((pixIn.red << 4) & 0x0F00) |
    ((pixIn.green) & 0x00F0) |
    (pixIn.blue >> 4)

    RWRETURN(pixOut)

#
# D3D9ConvR8G8B8A8ToL6V5U5
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
def D3D9ConvR8G8B8A8ToL6V5U5(pixIn):
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D9ConvR8G8B8A8ToL6V5U5"))

    pixOut = ((pixIn.blue << 8) & 0xFC00) |
    ((pixIn.green << 2) & 0x03E0) |
    (pixIn.red >> 3)

    RWRETURN(pixOut)

#
# D3D9ConvR8G8B8A8ToX8R8G8B8
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
def D3D9ConvR8G8B8A8ToX8R8G8B8(pixIn):
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D9ConvR8G8B8A8ToX8R8G8B8"))

    pixOut = ((RwUInt32)0xFF << 24) |
    (pixIn.red << 16) |
    (pixIn.green << 8) |
    (pixIn.blue)

    RWRETURN(pixOut)

#
# D3D9ConvR8G8B8A8ToX8B8G8R8
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
def D3D9ConvR8G8B8A8ToX8B8G8R8(pixIn):
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D9ConvR8G8B8A8ToX8B8G8R8"))

    pixOut = ((RwUInt32)0xFF << 24) |
    (pixIn.blue << 16) |
    (pixIn.green << 8) |
    (pixIn.red)

    RWRETURN(pixOut)

#
# D3D9ConvR8G8B8A8ToA8R8G8B8
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
def D3D9ConvR8G8B8A8ToA8R8G8B8(pixIn):
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D9ConvR8G8B8A8ToA8R8G8B8"))

    pixOut = (pixIn.alpha << 24) |
    (pixIn.red << 16) |
    (pixIn.green << 8) |
    (pixIn.blue)

    RWRETURN(pixOut)

#
# D3D9ConvR8G8B8A8ToA8B8G8R8
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
def D3D9ConvR8G8B8A8ToA8B8G8R8(pixIn):
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D9ConvR8G8B8A8ToA8B8G8R8"))

    pixOut = (pixIn.alpha << 24) |
    (pixIn.blue << 16) |
    (pixIn.green << 8) |
    (pixIn.red)

    RWRETURN(pixOut)

#
# D3D9ConvR8G8B8A8ToV8U8
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
def D3D9ConvR8G8B8A8ToV8U8(pixIn):
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D9ConvR8G8B8A8ToV8U8"))

    pixOut = (pixIn.red) | (pixIn.green << 8)

    RWRETURN(pixOut)

#
# D3D9ConvR8G8B8A8ToL8
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
def D3D9ConvR8G8B8A8ToL8(pixIn):
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D9ConvR8G8B8A8ToL8"))

    pixOut = ((pixIn.red * 30 + pixIn.green * 59 + pixIn.blue * 11) / 100)

    pixOut = ((pixOut * (pixIn.alpha)) / 0xff)

    RWRETURN(pixOut)

#
# D3D9ConvR8G8B8A8ToA8L8
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
def D3D9ConvR8G8B8A8ToA8L8(pixIn):
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D9ConvR8G8B8A8ToA8L8"))

    pixOut = ((pixIn.red * 30 + pixIn.green * 59 + pixIn.blue * 11) / 100)

    pixOut = (pixOut | (pixIn.alpha << 8))

    RWRETURN(pixOut)

#
# D3D9ConvR8G8B8A8ToL16
#
# On entry : A pointer to a RwRGBA to pack.
# On exit  : A RwUInt32 representing the packed RwRGBA.
RwUInt32: "static" = None
def D3D9ConvR8G8B8A8ToL16(pixIn):
    pixOut: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D9ConvR8G8B8A8ToL16"))

    pixOut = ( ((pixIn.red * 30 + pixIn.green * 59 + pixIn.blue * 11) * (pixIn.alpha)) / (100 * 0xff))

    pixOut = (pixOut * 0xff)

    RWRETURN(pixOut)

#
# _rwD3D9RGBToPixel
#
# Convert RwRGBA to device specific format
#
# On entry   : pixel - device specific colour out
# : col - colour to convert
# : format - pixel format
# On exit    : TRUE on success else FALSE.
RwBool
_rwD3D9RGBToPixel(void *pixelOut, void *colIn, RwInt32 format)
    rgba = colIn
    pixVal: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwD3D9RGBToPixel"))

    match format & rwRASTERFORMATPIXELFORMATMASK:
        case rwRASTERFORMATDEFAULT:
            # Default is 8888
            if not _rwD3D9RGBToPixel(pixVal, colIn, rwRASTERFORMAT8888):
                RWRETURN(False)
            break

        case rwRASTERFORMAT555:
            pixVal = D3D9ConvR8G8B8A8ToR5G5B5(rgba)
        break

        case rwRASTERFORMAT1555:
            pixVal = D3D9ConvR8G8B8A8ToA1R5G5B5(rgba)
        break

        case rwRASTERFORMAT565:
            pixVal = D3D9ConvR8G8B8A8ToR5G6B5(rgba)
        break

        case rwRASTERFORMAT4444:
            pixVal = D3D9ConvR8G8B8A8ToA4R4G4B4(rgba)
        break

        case rwRASTERFORMATLUM8:
            pixVal = D3D9ConvR8G8B8A8ToL8(rgba)
        break

        case rwRASTERFORMAT8888:
            pixVal = D3D9ConvR8G8B8A8ToA8R8G8B8(rgba)
        break

        case rwRASTERFORMAT888:
            pixVal = D3D9ConvR8G8B8A8ToX8R8G8B8(rgba)
        break

        case _:
            RWERROR((E_RW_INVRASTERFORMAT))
            RWRETURN(False)

    *pixelOut = pixVal

    RWRETURN(True)

#
# D3D9ConvR5G5B5ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvR5G5B5ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvR5G5B5ToR8G8B8A8"))

    pixOut.red = ((pixIn >> 7) & 0xF8)
    pixOut.green = ((pixIn >> 2) & 0xF8)
    pixOut.blue = ((pixIn << 3) & 0xF8)
    pixOut.alpha = 0xFF

    RWRETURNVOID()

#
# D3D9ConvR5G6B5ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvR5G6B5ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvR5G6B5ToR8G8B8A8"))

    pixOut.red = ((pixIn >> 8) & 0xF8)
    pixOut.green = ((pixIn >> 3) & 0xFC)
    pixOut.blue = ((pixIn << 3) & 0xF8)
    pixOut.alpha = 0xFF

    RWRETURNVOID()

#
# D3D9ConvL6V5U5ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvL6V5U5ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvL6V5U5ToR8G8B8A8"))

    pixOut.red = ((pixIn << 3) & 0xF8)
    pixOut.green = ((pixIn >> 2) & 0xF8)
    pixOut.blue = ((pixIn >> 8) & 0xFC)
    pixOut.alpha = 0xFF

    RWRETURNVOID()

#
# D3D9ConvA1R5G5B5ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvA1R5G5B5ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvA1R5G5B5ToR8G8B8A8"))

    if pixIn & 0x8000:
        pixOut.alpha = 0xFF
    else:
        pixOut.alpha = 0x00

    pixOut.red = ((pixIn >> 7) & 0xF8)
    pixOut.green = ((pixIn >> 2) & 0xF8)
    pixOut.blue = ((pixIn << 3) & 0xF8)

    RWRETURNVOID()

#
# D3D9ConvA4R4G4B4ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvA4R4G4B4ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvA4R4G4B4ToR8G8B8A8"))

    if (pixIn & 0xF000) == 0xF000:
        pixOut.alpha = 0xFF
    else:
        pixOut.alpha = ((pixIn >> 8) & 0xF0)

    pixOut.red = ((pixIn >> 4) & 0xF0)
    pixOut.green = ((pixIn >> 0) & 0xF0)
    pixOut.blue = ((pixIn << 4) & 0xF0)

    RWRETURNVOID()

#
# D3D9ConvA8R3G3B2ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvA8R3G3B2ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvA8R3G3B2ToR8G8B8A8"))

    pixOut.red = ((pixIn >> 0) & 0xE0)
    pixOut.green = ((pixIn << 3) & 0xE0)
    pixOut.blue = ((pixIn << 6) & 0xC0)
    pixOut.alpha = (pixIn >> 8)

    RWRETURNVOID()

#
# D3D9ConvR3G3B2ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvR3G3B2ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvR3G3B2ToR8G8B8A8"))

    pixOut.red = ((pixIn >> 0) & 0xE0)
    pixOut.green = ((pixIn << 3) & 0xE0)
    pixOut.blue = ((pixIn << 6) & 0xC0)
    pixOut.alpha = 0xFF

    RWRETURNVOID()

#
# D3D9ConvX4R4G4B4ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvX4R4G4B4ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvX4R4G4B4ToR8G8B8A8"))

    pixOut.red = ((pixIn >> 4) & 0xF0)
    pixOut.green = ((pixIn >> 0) & 0xF0)
    pixOut.blue = ((pixIn << 4) & 0xF0)
    pixOut.alpha = 0xFF

    RWRETURNVOID()

#
# D3D9ConvX8R8G8B8ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvX8R8G8B8ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvX8R8G8B8ToR8G8B8A8"))

    pixOut.red = ((pixIn >> 16) & 0xFF)
    pixOut.green = ((pixIn >> 8) & 0xFF)
    pixOut.blue = ((pixIn) & 0xFF)
    pixOut.alpha = 0xFF

    RWRETURNVOID()

#
# D3D9ConvX8B8G8R8ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvX8B8G8R8ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvX8B8G8R8ToR8G8B8A8"))

    pixOut.red = ((pixIn) & 0xFF)
    pixOut.green = ((pixIn >> 8) & 0xFF)
    pixOut.blue = ((pixIn >> 16) & 0xFF)
    pixOut.alpha = 0xFF

    RWRETURNVOID()

#
# D3D9ConvV8U8ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvV8U8ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvV8U8ToR8G8B8A8"))

    pixOut.red = ((pixIn) & 0xFF)
    pixOut.green = ((pixIn >> 8) & 0xFF)
    pixOut.blue = 0
    pixOut.alpha = 0xFF

    RWRETURNVOID()

#
# D3D9ConvA8R8G8B8ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvA8R8G8B8ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvA8R8G8B8ToR8G8B8A8"))

    pixOut.red = ((pixIn >> 16) & 0xFF)
    pixOut.green = ((pixIn >> 8) & 0xFF)
    pixOut.blue = ((pixIn) & 0xFF)
    pixOut.alpha = ((pixIn >> 24) & 0xFF)

    RWRETURNVOID()

#
# D3D9ConvA8B8G8R8ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvA8B8G8R8ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvA8B8G8R8ToR8G8B8A8"))

    pixOut.red = ((pixIn) & 0xFF)
    pixOut.green = ((pixIn >> 8) & 0xFF)
    pixOut.blue = ((pixIn >> 16) & 0xFF)
    pixOut.alpha = ((pixIn >> 24) & 0xFF)

    RWRETURNVOID()

#
# D3D9ConvL8ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvL8ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvL8ToR8G8B8A8"))

    pixOut.red = pixIn
    pixOut.green = pixIn
    pixOut.blue = pixIn
    pixOut.alpha = 0xFF

    RWRETURNVOID()

#
# D3D9ConvA8ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvA8ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvA8ToR8G8B8A8"))

    pixOut.red = 0xFF
    pixOut.green = 0xFF
    pixOut.blue = 0xFF
    pixOut.alpha = pixIn

    RWRETURNVOID()

#
# D3D9ConvA4L4ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvA4L4ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvA4L4ToR8G8B8A8"))

    pixOut.red = (pixIn << 4)
    pixOut.green = (pixIn << 4)
    pixOut.blue = (pixIn << 4)

    if pixIn >= 0xF0:
        pixOut.alpha = 0xFF
    else:
        pixOut.alpha = (pixIn & 0xF0)

    RWRETURNVOID()

#
# D3D9ConvA8L8ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvA8L8ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvA8L8ToR8G8B8A8"))

    pixOut.red = (pixIn & 0xFF)
    pixOut.green = (pixIn & 0xFF)
    pixOut.blue = (pixIn & 0xFF)
    pixOut.alpha = ((pixIn >> 8) & 0xFF)

    RWRETURNVOID()

#
# D3D9ConvL16ToR8G8B8A8
#
# On entry : A pointer to a RwRGBA that is the unpacked pixel value.
# On exit  : A RwUInt32 representing the packed pixel value.
void: "static" = None
def D3D9ConvL16ToR8G8B8A8(pixOut, pixIn):
    RWFUNCTION(RWSTRING("D3D9ConvL16ToR8G8B8A8"))

    pixOut.red = ((pixIn >> 8) & 0xFF)
    pixOut.green = ((pixIn >> 8) & 0xFF)
    pixOut.blue = ((pixIn >> 8) & 0xFF)
    pixOut.alpha = 0xFF

    RWRETURNVOID()

#
# _rwD3D9PixelToRGB
#
# Convert device specific colour to RwRGBA
#
# On entry   : rgbOut - RwRGBA out
# : pixel - Pixel in
# : Pixel format
# On exit    : TRUE on success
RwBool
_rwD3D9PixelToRGB(void *rgbOut, void *pixel, RwInt32 format)
    rgba = rgbOut

    RWFUNCTION(RWSTRING("_rwD3D9PixelToRGB"))

    if format & rwRASTERFORMATPAL8:
        *rgba = *(pixel)
    else:
        match format & rwRASTERFORMATPIXELFORMATMASK:
            #
            # case rwRASTERFORMATDEFAULT:
            # D3D9ConvA8R8G8B8ToR8G8B8A8(rgba, *(RwInt32 *)pixel);
            # break;

            case rwRASTERFORMAT555:
                D3D9ConvR5G5B5ToR8G8B8A8(rgba, *pixel)
            break

            case rwRASTERFORMAT1555:
                D3D9ConvA1R5G5B5ToR8G8B8A8(rgba, *pixel)
            break

            case rwRASTERFORMAT565:
                D3D9ConvR5G6B5ToR8G8B8A8(rgba, *pixel)
            break

            case rwRASTERFORMAT4444:
                D3D9ConvA4R4G4B4ToR8G8B8A8(rgba, *pixel)
            break

            case rwRASTERFORMATLUM8:
                D3D9ConvL8ToR8G8B8A8(rgba, *pixel)
            break

            case rwRASTERFORMAT8888:
                D3D9ConvA8R8G8B8ToR8G8B8A8(rgba, *pixel)
            break

            case rwRASTERFORMAT888:
                D3D9ConvX8R8G8B8ToR8G8B8A8(rgba, *pixel)
            break

            case _:
                RWERROR((E_RW_INVRASTERFORMAT))
                RWRETURN(False)

    RWRETURN(True)


#
# D3D9SelectUnconvertFn
#
# On entry :
# On exit  :
D3D9PixUnconvertFn: "static" = None
def D3D9SelectUnconvertFn(d3dFormat):
    result = None

    RWFUNCTION(RWSTRING("D3D9SelectUnconvertFn"))

    match d3dFormat:
        case D3DFMT_X1R5G5B5:
            result = D3D9ConvR5G5B5ToR8G8B8A8
        break

        case D3DFMT_R5G6B5:
            result = D3D9ConvR5G6B5ToR8G8B8A8
        break

        case D3DFMT_A1R5G5B5:
            result = D3D9ConvA1R5G5B5ToR8G8B8A8
        break

        case D3DFMT_A4R4G4B4:
            result = D3D9ConvA4R4G4B4ToR8G8B8A8
        break

        case D3DFMT_L8:
            result = D3D9ConvL8ToR8G8B8A8
        break

        case D3DFMT_A8:
            result = D3D9ConvA8ToR8G8B8A8
        break

        case D3DFMT_X8R8G8B8:
            result = D3D9ConvX8R8G8B8ToR8G8B8A8
        break

        case D3DFMT_A8R8G8B8:
            result = D3D9ConvA8R8G8B8ToR8G8B8A8
        break

        case D3DFMT_A8R3G3B2:
            result = D3D9ConvA8R3G3B2ToR8G8B8A8
        break

        case D3DFMT_R3G3B2:
            result = D3D9ConvR3G3B2ToR8G8B8A8
        break

        case D3DFMT_X4R4G4B4:
            result = D3D9ConvX4R4G4B4ToR8G8B8A8
        break

        case D3DFMT_A4L4:
            result = D3D9ConvA4L4ToR8G8B8A8
        break

        case D3DFMT_A8L8:
            result = D3D9ConvA8L8ToR8G8B8A8
        break

        case D3DFMT_L16:
            result = D3D9ConvL16ToR8G8B8A8
        break

        case D3DFMT_V8U8:
            case D3DFMT_CxV8U8:
                result = D3D9ConvV8U8ToR8G8B8A8
        break

        case D3DFMT_L6V5U5:
            result = D3D9ConvL6V5U5ToR8G8B8A8
        break

        case D3DFMT_A8B8G8R8:
            case D3DFMT_Q8W8V8U8:
                result = D3D9ConvA8B8G8R8ToR8G8B8A8
        break

        case D3DFMT_X8B8G8R8:
            case D3DFMT_X8L8V8U8:
                result = D3D9ConvX8B8G8R8ToR8G8B8A8
        break

        case _:
            # #if defined(RWDEBUG)
            RwDebugSendMessage(rwDEBUGMESSAGE, "D3D9SelectUnconvertFn", "Pixel format not supported.")
        # #endif
        break

    RWRETURN(result)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# *
# - Raster to image conversion -                       *
# *
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
void: "static" = None
def D3D9Image32GetFromD3D9Raster(image, raster):
    topRaster: "RwRaster" = None
    rasExt: "_rwD3D9RasterExt" = None
    unconvFn: "D3D9PixUnconvertFn" = None
    RwInt32 j, i
    dstPixel: "RwRGBA" = None

    RWFUNCTION(RWSTRING("D3D9Image32GetFromD3D9Raster"))

    topRaster = RwRasterGetParent(raster)

    # Get the raster plugin data
    rasExt = RASTEREXTFROMCONSTRASTER(topRaster)

    unconvFn = D3D9SelectUnconvertFn(rasExt.d3dFormat)
    RWASSERT(unconvFn != None)

    match RwRasterGetDepth(raster):
        case 4:
            case 8:
                srcPixel: "RwUInt8" = None

                for j in range(0, raster.height):
                    srcPixel = (raster.cpPixels + (raster.stride * j))
                    dstPixel = (image.cpPixels + (image.stride * j))

                    i = raster.width
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        unconvFn(dstPixel, *srcPixel)

                        srcPixel += 1
                        dstPixel += 1
                    while i -= 1:
                        pass  # TODO(snake): port the rest of this
            break

        case 16:
            srcPixel: "RwUInt16" = None

            for j in range(0, raster.height):
                srcPixel = (raster.cpPixels + (raster.stride * j))
                dstPixel = (image.cpPixels + (image.stride * j))

                i = raster.width
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    unconvFn(dstPixel, *srcPixel)

                    srcPixel += 1
                    dstPixel += 1
                while i -= 1:
                    pass  # TODO(snake): port the rest of this
            break

        case 32:
            srcPixel: "RwUInt32" = None

            for j in range(0, raster.height):
                srcPixel = (raster.cpPixels + (raster.stride * j))
                dstPixel = (image.cpPixels + (image.stride * j))

                i = raster.width
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    unconvFn(dstPixel, *srcPixel)

                    srcPixel += 1
                    dstPixel += 1
                while i -= 1:
                    pass  # TODO(snake): port the rest of this
            break

        case _:
            RWERROR((E_RW_INVRASTERDEPTH))
        break

    RWRETURNVOID()

#
# D3D9Image32GetFromRaster
#
# Convert raster into a 32bit image
#
# On entry   : image - destination image to receive the raster's image
# : raster - source raster to convert
#
# On exit    :
void: "static" = None
def D3D9Image32GetFromRaster(image, raster):
    RWFUNCTION(RWSTRING("D3D9Image32GetFromRaster"))

    # Non standard format
    if (RwRasterGetFormat(raster) & rwRASTERFORMATPIXELFORMATMASK) == 0:
        D3D9Image32GetFromD3D9Raster(image, raster)
    else:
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
                    topRaster: "RwRaster" = None
                    rasExt: "_rwD3D9RasterExt" = None
                    srcPixel: "RwUInt32" = None
                    dstPixel: "RwRGBA" = None
                    RwInt32 j, i

                    topRaster = RwRasterGetParent(raster)

                    # Get the raster plugin data
                    rasExt = RASTEREXTFROMCONSTRASTER(topRaster)

                    if rasExt.d3dFormat == D3DFMT_X8R8G8B8:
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
                        elif rasExt.d3dFormat == D3DFMT_A8R8G8B8:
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
                        elif rasExt.d3dFormat == D3DFMT_A2R10G10B10:
                            for j in range(0, raster.height):
                                srcPixel = (raster.cpPixels + (raster.stride * j))
                                dstPixel = (image.cpPixels + (image.stride * j))

                                i = raster.width
                                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                                    pixIn = *srcPixel

                                    srcPixel += 1

                                    dstPixel.red = ((pixIn >> 22) & 0xFF)
                                    dstPixel.green = ((pixIn >> 12) & 0xFF)
                                    dstPixel.blue = ((pixIn >> 2) & 0xFF)
                                    dstPixel.alpha = ((pixIn >> 30) * (0xff / 0x03))

                                    dstPixel += 1
                                while i -= 1:
                                    pass  # TODO(snake): port the rest of this
                        else:
                            D3D9Image32GetFromD3D9Raster(image, raster)
            break

            case _:
                RWERROR((E_RW_INVRASTERDEPTH))
            break

    RWRETURNVOID()

#
# D3D9Image8GetFromRaster
#
# Convert raster into a palettized image
#
# On entry   : image - destination image to receive the raster's image
# : raster - source raster to convert
#
# On exit    :
void: "static" = None
def D3D9Image8GetFromRaster(image, raster):
    RWFUNCTION(RWSTRING("D3D9Image8GetFromRaster"))

    if RwRasterGetDepth(raster) == 8 and (RwRasterGetFormat(raster) & rwRASTERFORMATPIXELFORMATMASK) != 0:
        y: "RwInt32" = None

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
    else:
        RWERROR((E_RW_DEVICEERROR, RWSTRING("Conversion from non palettised rasters to 8bit images is not supported")))

    RWRETURNVOID()

#
# _rwD3D9ImageGetFromRaster
#
# Convert raster to image
#
# On entry   : image - destination image to receive the raster's image
# : raster - source raster to convert
# On exit    : TRUE on success
RwBool
_rwD3D9ImageGetFromRaster(void *imageIn, void *rasterIn, RwInt32 unused3 __RWUNUSED__)
    image = imageIn
    raster = rasterIn
    rasterLocked = False
    paletteLocked = False
    rasExt: "_rwD3D9RasterExt" = None

    RWFUNCTION(RWSTRING("_rwD3D9ImageGetFromRaster"))

    # Check if raster is compressed and fail
    rasExt = RASTEREXTFROMCONSTRASTER(raster)
    if rasExt.compressed:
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
        D3D9Image32GetFromRaster(image, raster)
    elif 8 == RwImageGetDepth(image):
        D3D9Image8GetFromRaster(image, raster)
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
# _rwD3D9ImageFindFormat
#
# Finds a raster format from analyzing the images pixels
#
# On entry   : Image - The image to analyze.
# : format - The variable to hold the returned format.
# On exit    :
RwUInt32
_rwD3D9ImageFindFormat(RwImage *image)
    depth: "RwInt32" = None
    format: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rwD3D9ImageFindFormat"))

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
            if _RwD3D9AdapterInformation.displayDepth > 16:
                if _rwD3D9CheckValidTextureFormat(D3DFMT_A8R8G8B8):
                    format = rwRASTERFORMAT8888
                elif _rwD3D9CheckValidTextureFormat(D3DFMT_A4R4G4B4):
                    format = rwRASTERFORMAT4444
                else:
                    format = rwRASTERFORMAT1555
            else:
                if _rwD3D9CheckValidTextureFormat(D3DFMT_A4R4G4B4):
                    format = rwRASTERFORMAT4444
                else:
                    format = rwRASTERFORMAT1555
        elif alphaBits:
            if _RwD3D9AdapterInformation.displayDepth > 16:
                if _rwD3D9CheckValidTextureFormat(D3DFMT_A8R8G8B8):
                    format = rwRASTERFORMAT8888
                else:
                    format = rwRASTERFORMAT1555
            else:
                format = rwRASTERFORMAT1555
        else:
            if _RwD3D9AdapterInformation.displayDepth > 16:
                if _rwD3D9CheckValidTextureFormat(D3DFMT_X8R8G8B8):
                    format = rwRASTERFORMAT888
                else:
                    format = rwRASTERFORMAT565
            else:
                format = rwRASTERFORMAT565

    RWRETURN(format)

#
# _rwD3D9ImageFindRasterFormat
#
# On entry   : Raster (OUT)
# : Image
# : Flags
# On exit    : TRUE on success
RwBool
_rwD3D9ImageFindRasterFormat(void *raster, void *image, RwInt32 flags)
    ras = raster
    im = image

    RWFUNCTION(RWSTRING("_rwD3D9ImageFindRasterFormat"))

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
            _rwD3D9CheckRasterSize(&(ras.width), &(ras.height), flags)

            # Find the image format
            format = _rwD3D9ImageFindFormat(im)

            # rwRASTERTYPENORMAL - 'Linear' textures can not have mip maps
            RWASSERT(not ((rwRASTERFORMATMIPMAP | rwRASTERFORMATAUTOMIPMAP) & flags))

            # Only Mipmap if actually requested
            format |= flags & ~(rwRASTERFORMATMIPMAP | rwRASTERFORMATAUTOMIPMAP)

            # Check format
            RWRETURN(_rwD3D9CheckRasterFormat(raster, format | (flags & rwRASTERTYPEMASK)))

        case rwRASTERTYPETEXTURE:
            case rwRASTERTYPECAMERATEXTURE:
                format: "RwUInt32" = None

                # Check size
                _rwD3D9CheckRasterSize(&(ras.width), &(ras.height), flags)

                # Find the image format
                format = _rwD3D9ImageFindFormat(im)

                # Only Mipmap if actually requested
                format |= flags & (rwRASTERFORMATMIPMAP | rwRASTERFORMATAUTOMIPMAP)

                # Check format
                RWRETURN(_rwD3D9CheckRasterFormat(raster, format | (flags & rwRASTERTYPEMASK)))

        case rwRASTERTYPECAMERA:
            case rwRASTERTYPEZBUFFER:
                # Just take the default case
                RWRETURN(_rwD3D9CheckRasterFormat(raster, flags))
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
# D3D9SelectConvertFn
#
# On entry :
# On exit  :
D3D9PixConvertFn: "static" = None
def D3D9SelectConvertFn(d3dFormat):
    result = None

    RWFUNCTION(RWSTRING("D3D9SelectConvertFn"))

    match d3dFormat:
        case D3DFMT_X1R5G5B5:
            result = D3D9ConvR8G8B8A8ToR5G5B5
        break

        case D3DFMT_R5G6B5:
            result = D3D9ConvR8G8B8A8ToR5G6B5
        break

        case D3DFMT_A1R5G5B5:
            result = D3D9ConvR8G8B8A8ToA1R5G5B5
        break

        case D3DFMT_A4R4G4B4:
            result = D3D9ConvR8G8B8A8ToA4R4G4B4
        break

        case D3DFMT_A8R3G3B2:
            result = D3D9ConvR8G8B8A8ToA8R3G3B2
        break

        case D3DFMT_L8:
            result = D3D9ConvR8G8B8A8ToL8
        break

        case D3DFMT_X8R8G8B8:
            result = D3D9ConvR8G8B8A8ToX8R8G8B8
        break

        case D3DFMT_A8R8G8B8:
            result = D3D9ConvR8G8B8A8ToA8R8G8B8
        break

        case D3DFMT_X4R4G4B4:
            result = D3D9ConvR8G8B8A8ToR4G4B4
        break

        case D3DFMT_A8L8:
            result = D3D9ConvR8G8B8A8ToA8L8
        break

        case D3DFMT_L16:
            result = D3D9ConvR8G8B8A8ToL16
        break

        case D3DFMT_V8U8:
            case D3DFMT_CxV8U8:
                result = D3D9ConvR8G8B8A8ToV8U8
        break

        case D3DFMT_L6V5U5:
            result = D3D9ConvR8G8B8A8ToL6V5U5
        break

        case D3DFMT_A8B8G8R8:
            case D3DFMT_Q8W8V8U8:
                result = D3D9ConvR8G8B8A8ToA8B8G8R8
        break

        case D3DFMT_X8B8G8R8:
            case D3DFMT_X8L8V8U8:
                result = D3D9ConvR8G8B8A8ToX8B8G8R8
        break

        case _:
            # #if defined(RWDEBUG)
            RwDebugSendMessage(rwDEBUGMESSAGE, "D3D9SelectConvertFn", "Pixel format not supported.")
        # #endif
        break

    RWRETURN(result)

#
# D3D9PalettizeImage
#
# On entry   : srcImage - The image to palettize, must be 32Bit in depth.
# : depth - The depth of the palletized image.
#
# On exit    : An RwImage pointer to a new palletized image else NULL.
static RwImage *
def D3D9PalettizeImage(srcImage, depth):
    palQuant: "RwPalQuant" = None
    palImage: "RwImage" = None

    RWFUNCTION(RWSTRING("D3D9PalettizeImage"))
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
# D3D9RasterPalletizedSetFromImage
#
# On entry   : Raster
# : Image
#
# NOTE - CURRENTLY WE DON'T SUPPORT SETTING OF A PARTIAL RASTER
# HERE - IE, IF THE RASTER TO BE SET IS A SUB-RASTER
#
# On exit    :
void: "static" = None
def D3D9RasterPalletizedSetFromImage(raster, image):
    rasExt: "_rwD3D9RasterExt" = None
    RwInt32 y, x

    RWFUNCTION(RWSTRING("D3D9RasterPalletizedSetFromImage"))
    RWASSERT(raster)
    RWASSERT(image)

    # Get the raster plugin data
    rasExt = RASTEREXTFROMRASTER(raster)

    if (RwRasterGetFormat(raster) & rwRASTERFORMATPIXELFORMATMASK) != rwRASTERFORMATLUM8:
        if (4 == image.depth) or (8 == image.depth):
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

            # lockedMipLevel - set in _rwD3D9RasterLock
            if rasExt.lockedMipLevel == 0 and raster.palette:
                # #if defined(MIPCOLPAL)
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

            palImage = D3D9PalettizeImage(image, RwRasterGetDepth(raster))
            RWASSERT(palImage)

            if not palImage:
                RWRETURNVOID()

            if rasExt.alpha:
                rasFormat: "RwInt32" = None

                rasFormat = _rwD3D9ImageFindFormat(palImage)

                if (rasFormat & rwRASTERFORMATPIXELFORMATMASK) == rwRASTERFORMAT888:
                    raster.cFormat &= (~rwRASTERFORMAT8888)>>8

                    raster.cFormat |= (rwRASTERFORMAT888 >> 8)

                    rasExt.alpha = 0

            D3D9RasterPalletizedSetFromImage(raster, palImage)

            RwImageDestroy(palImage)
    elif rasExt.d3dFormat == D3DFMT_R3G3B2:
        if (4 == image.depth) or (8 == image.depth):
            packed = [None] * 256  # was RwUInt8[256]

            x = (1 << image.depth)
            for y in range(0, x):
                pixIn = &(image.palette[y])

                pixOut = ( ((pixIn.red >> 5) << 5) | ((pixIn.green >> 5) << 2) | (pixIn.blue >> 6) )

                packed[y] = pixOut

            for y in range(0, raster.height):
                srcPixel: "RwUInt8" = None
                dstPixel: "RwUInt8" = None

                srcPixel = (image.cpPixels + (image.stride * y))
                dstPixel = raster.cpPixels + (raster.stride * y)

                for x in range(0, raster.width):
                    *dstPixel = packed[*srcPixel]

                    srcPixel += 1
                    dstPixel += 1
        else:
            for y in range(0, raster.height):
                srcPixel: "RwRGBA" = None
                dstPixel: "RwUInt8" = None

                srcPixel = (image.cpPixels + (image.stride * y))
                dstPixel = raster.cpPixels + (raster.stride * y)

                for x in range(0, raster.width):
                    pixOut = ( ((srcPixel.red >> 5) << 5) | ((srcPixel.green >> 5) << 2) | (srcPixel.blue >> 6) )

                    *dstPixel = pixOut

                    srcPixel += 1
                    dstPixel += 1
    elif rasExt.d3dFormat == D3DFMT_A4L4:
        if (4 == image.depth) or (8 == image.depth):
            packedgreyscale = [None] * 256  # was RwUInt8[256]

            x = (1 << image.depth)
            for y in range(0, x):
                pixIn = &(image.palette[y])
                pixOut = (((pixIn.red * 30 + pixIn.green * 59 + pixIn.blue * 11) / 100) >> 4)

                packedgreyscale[y] = (pixOut | (pixIn.alpha & 0xf0))

            for y in range(0, raster.height):
                srcPixel: "RwUInt8" = None
                dstPixel: "RwUInt8" = None

                srcPixel = (image.cpPixels + (image.stride * y))
                dstPixel = raster.cpPixels + (raster.stride * y)

                for x in range(0, raster.width):
                    *dstPixel = packedgreyscale[*srcPixel]

                    srcPixel += 1
                    dstPixel += 1
        else:
            for y in range(0, raster.height):
                srcPixel: "RwRGBA" = None
                dstPixel: "RwUInt8" = None

                srcPixel = (image.cpPixels + (image.stride * y))
                dstPixel = raster.cpPixels + (raster.stride * y)

                for x in range(0, raster.width):
                    pixOut = (((srcPixel.red * 30 + srcPixel.green * 59 + srcPixel.blue * 11) / 100) >> 4)

                    *dstPixel = (pixOut | (srcPixel.alpha & 0xf0))

                    srcPixel += 1
                    dstPixel += 1
    elif rasExt.d3dFormat == D3DFMT_A8:
        if (4 == image.depth) or (8 == image.depth):
            alpha = [None] * 256  # was RwUInt8[256]

            x = (1 << image.depth)
            for y in range(0, x):
                pixIn = &(image.palette[y])

                alpha[y] = pixIn.alpha

            for y in range(0, raster.height):
                srcPixel: "RwUInt8" = None
                dstPixel: "RwUInt8" = None

                srcPixel = (image.cpPixels + (image.stride * y))
                dstPixel = raster.cpPixels + (raster.stride * y)

                for x in range(0, raster.width):
                    *dstPixel = alpha[*srcPixel]

                    srcPixel += 1
                    dstPixel += 1
        else:
            for y in range(0, raster.height):
                srcPixel: "RwRGBA" = None
                dstPixel: "RwUInt8" = None

                srcPixel = (image.cpPixels + (image.stride * y))
                dstPixel = raster.cpPixels + (raster.stride * y)

                for x in range(0, raster.width):
                    *dstPixel = srcPixel.alpha

                    srcPixel += 1
                    dstPixel += 1
    else:
        # I suppose it's a LUM8 format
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
# D3D9Raster16LinearSetFromImage
#
# On entry   : Raster
# : Image
#
# NOTE - CURRENTLY WE DON'T SUPPORT SETTING OF A PARTIAL RASTER
# HERE - IE, IF THE RASTER TO BE SET IS A SUB-RASTER
#
# On exit    : TRUE on success
void: "static" = None
def D3D9Raster16LinearSetFromImage(ras, image):
    rasExt: "_rwD3D9RasterExt" = None
    RwInt32 x, y

    RWFUNCTION(RWSTRING("D3D9Raster16LinearSetFromImage"))
    RWASSERT(ras)
    RWASSERT(image)

    rasExt = RASTEREXTFROMRASTER(ras)

    if (image.depth == 4) or (image.depth == 8):
        convFn: "D3D9PixConvertFn" = None
        pal16 = [None] * 256  # was RwUInt16[256]

        # Choose a pixel convertor function
        convFn = D3D9SelectConvertFn(rasExt.d3dFormat)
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
        match rasExt.d3dFormat:
            case D3DFMT_X1R5G5B5:
                for y in range(0, ras.height):
                    srcPixel = (image.cpPixels + y * image.stride)
                    dstPixel = ((((ras.cpPixels)) + (ras.stride * y)))

                    for x in range(0, ras.width):
                        *dstPixel = (RwUInt16)
                        (((srcPixel.red << 7) & 0x7C00) | ((srcPixel.green << 2) & 0x03E0) | (srcPixel.blue >> 3))
                        srcPixel += 1
                        dstPixel += 1
            break

            case D3DFMT_R5G6B5:
                for y in range(0, ras.height):
                    srcPixel = (image.cpPixels + y * image.stride)
                    dstPixel = ((((ras.cpPixels)) + (ras.stride * y)))

                    for x in range(0, ras.width):
                        *dstPixel = (RwUInt16)
                        (((srcPixel.red << 8) & 0xF800) | ((srcPixel.green << 3) & 0x07E0) | (srcPixel.blue >> 3))
                        srcPixel += 1
                        dstPixel += 1
            break

            case D3DFMT_A1R5G5B5:
                for y in range(0, ras.height):
                    srcPixel = (image.cpPixels + y * image.stride)
                    dstPixel = ((((ras.cpPixels)) + (ras.stride * y)))

                    for x in range(0, ras.width):
                        *dstPixel = (RwUInt16)
                        (((srcPixel.alpha << 8) & 0x8000) | ((srcPixel.red << 7) & 0x7C00) | ((srcPixel.green << 2) & 0x03E0) | (srcPixel.blue >> 3))
                        srcPixel += 1
                        dstPixel += 1
            break

            case D3DFMT_A4R4G4B4:
                for y in range(0, ras.height):
                    srcPixel = (image.cpPixels + y * image.stride)
                    dstPixel = ((((ras.cpPixels)) + (ras.stride * y)))

                    for x in range(0, ras.width):
                        *dstPixel = (RwUInt16)
                        (((srcPixel.alpha << 8) & 0xF000) | ((srcPixel.red << 4) & 0x0F00) | ((srcPixel.green) & 0x00F0) | (srcPixel.blue >> 4))
                        srcPixel += 1
                        dstPixel += 1
            break

            case _:
                convFn: "D3D9PixConvertFn" = None

                # Choose a pixel convertor function
                convFn = D3D9SelectConvertFn(rasExt.d3dFormat)
                RWASSERT(None != convFn)

                for y in range(0, ras.height):
                    srcPixel = (image.cpPixels + y * image.stride)
                    dstPixel = ((((ras.cpPixels)) + (ras.stride * y)))

                    for x in range(0, ras.width):
                        *dstPixel = convFn(srcPixel)
                        srcPixel += 1
                        dstPixel += 1
            break

    RWRETURNVOID()

#
# D3D9Raster24_32LinearSetFromImage
#
# On entry   : Raster
# : Image
#
# NOTE - CURRENTLY WE DON'T SUPPORT SETTING OF A PARTIAL RASTER
# HERE - IE, IF THE RASTER TO BE SET IS A SUB-RASTER
#
# On exit    :
void: "static" = None
def D3D9Raster24_32LinearSetFromImage(ras, image):
    RwInt32 x, y
    rasExt: "_rwD3D9RasterExt" = None
    alpha = 0

    RWFUNCTION(RWSTRING("D3D9Raster24_32LinearSetFromImage"))
    RWASSERT(ras)
    RWASSERT(image)

    rasExt = RASTEREXTFROMRASTER(ras)

    if (4 == image.depth) or (8 == image.depth):
        pal32 = [None] * 256  # was RwUInt32[256]

        if (RwRasterGetFormat(ras) & rwRASTERFORMATPIXELFORMATMASK) == rwRASTERFORMAT888:
            alpha = 0xff

            for x in range(0, (1 << image.depth)):
                pixIn = &(image.palette[x])

                pal32[x] = ((RwUInt32)0xFF000000) |
                (pixIn.red << 16) |
                (pixIn.green << 8) |
                (pixIn.blue)

        elif (RwRasterGetFormat(ras) & rwRASTERFORMATPIXELFORMATMASK) == rwRASTERFORMAT8888:
            alpha = 0

            for x in range(0, (1 << image.depth)):
                pixIn = &(image.palette[x])

                pal32[x] = (pixIn.alpha << 24) |
                (pixIn.red << 16) |
                (pixIn.green << 8) |
                (pixIn.blue)
        else:
            convFn: "D3D9PixConvertFn" = None

            # Choose a pixel convertor function
            convFn = D3D9SelectConvertFn(rasExt.d3dFormat)
            RWASSERT(None != convFn)

            alpha = _rwD3D9PixelFormatInfo[rasExt.d3dFormat].alpha

            for x in range(0, (1 << image.depth)):
                pixIn = &(image.palette[x])

                pal32[x] = convFn(pixIn)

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
        else:
            convFn: "D3D9PixConvertFn" = None

            # Choose a pixel convertor function
            convFn = D3D9SelectConvertFn(rasExt.d3dFormat)
            RWASSERT(None != convFn)

            alpha = _rwD3D9PixelFormatInfo[rasExt.d3dFormat].alpha

            for y in range(0, ras.height):
                srcPixel: "RwRGBA" = None
                dstPixel: "RwUInt32" = None

                srcPixel = (image.cpPixels + (image.stride * y))
                dstPixel = (ras.cpPixels + (ras.stride * y))

                for x in range(0, ras.width):
                    *dstPixel = convFn(srcPixel)

                    srcPixel += 1
                    dstPixel += 1

    if alpha < 0xff:
        rasExt.alpha = 1

        # Only changed the parent if we have an alpha channel
        if ras != ras.parent:
            rasExtParent: "_rwD3D9RasterExt" = None

            rasExtParent = RASTEREXTFROMRASTER(ras.parent)

            rasExtParent.alpha = 1
    else:
        rasExt.alpha = 0

    RWRETURNVOID()

#
# _rwD3D9RasterSetFromImage
#
# The raster is only set if it has a valid pixel pointer
#
# On entry   : Raster (MODIFY)
# : Image
# : Flags
# On exit    : TRUE on success
RwBool
_rwD3D9RasterSetFromImage(void *rasterIn, void *image, RwInt32 unused3 __RWUNUSED__)
    img = image
    raster = rasterIn
    rasExt: "_rwD3D9RasterExt" = None
    format: "RwInt32" = None
    rasterLocked = False
    paletteLocked = False
    imgSrc: "RwImage" = None

    RWFUNCTION(RWSTRING("_rwD3D9RasterSetFromImage"))

    rasExt = RASTEREXTFROMRASTER(raster)

    # Check if raster is compressed and fail
    if rasExt.compressed:
        RWERROR((E_RW_DEVICEERROR, RWSTRING("Conversion to compressed rasters is not supported.")))

        RWRETURN(False)

    # What kind of raster do we have
    format = RwRasterGetFormat(raster)
    RWASSERT(rwRASTERFORMAT16 != format)
    RWASSERT(rwRASTERFORMAT24 != format)
    RWASSERT(rwRASTERFORMAT32 != format)

    # Normal type rasters are created with alpha by default
    if raster.cType == rwRASTERTYPENORMAL:
        rasFormat: "RwInt32" = None

        rasFormat = _rwD3D9ImageFindFormat(img)

        rasExt.alpha = _rwRasterConvTable[FMT2TBL(rasFormat)].alpha
    else:
        if rasExt.d3dFormat == D3DFMT_P8:
            if (format & rwRASTERFORMATPIXELFORMATMASK) == rwRASTERFORMAT8888:
                rasExt.alpha = True
            else:
                rasExt.alpha = False
        else:
            rasExt.alpha = _rwD3D9PixelFormatInfo[rasExt.d3dFormat].alpha

    # Check the alpha flag of the parent
    if rasExt.alpha:
        if raster != raster.parent:
            rasExtParent: "_rwD3D9RasterExt" = None

            rasExtParent = RASTEREXTFROMRASTER(raster.parent)

            rasExtParent.alpha = 1

    # If the size is different, we need to rescale the image
    if raster.width != img.width or raster.height != img.height:
        imgSrc = RwImageCreateResample(img, raster.width, raster.height)
    else:
        imgSrc = img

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
                D3D9RasterPalletizedSetFromImage(raster, imgSrc)
        break

        case 16:
            D3D9Raster16LinearSetFromImage(raster, imgSrc)
        break

        case 24:
            case 32:
                D3D9Raster24_32LinearSetFromImage(raster, imgSrc)
        break

        case 64:
            case 128:
                # #if defined(RWDEBUG)
                RwDebugSendMessage(rwDEBUGMESSAGE, "_rwD3D9RasterSetFromImage", "Conversion to wide pixel formats is not supported.")
        # #endif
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
