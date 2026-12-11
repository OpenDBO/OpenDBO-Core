# -*- coding: utf-8 -*-
"""
DboClient/Client/Addin/Devil/devil_internal_exports.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Addin/Devil/devil_internal_exports.h` (151 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------
#
# ImageLib Sources
# Copyright (C) 2000-2002 by Denton Woods
# Last modified: 02/19/2002 <--Y2K Compliant! =]
#
# Filename: IL/devil_internal_exports.h
#
# Description: Internal stuff for DevIL (IL, ILU and ILUT)
#
#-----------------------------------------------------------------------------

# #ifndef IL_EXPORTS_H  (preprocessor? i barely know her)
IL_EXPORTS_H = True

from IL.il import *  # noqa: F403 (it is fine)

# #ifndef NOINLINE
# #ifndef INLINE
# #if defined(__GNUC__)
INLINE = extern inline
# #elif defined(_MSC_VER)
NOINLINE = True
INLINE = True
##define INLINE  __inline
# #else
INLINE = inline
# #endif
# #endif
# #else
INLINE = True
# #endif //NOINLINE

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif

    IL_MAX = lambda a,b: (((a) > (b)) ? (a) : (b))
    IL_MIN = lambda a,b: (((a) < (b)) ? (a) : (b))


    # Basic Palette struct
    @dataclass  # was a struct
    class ILpal:
        self.Palette: "ILubyte" = None  # the image palette (if any)
        self.PalSize: "ILuint" = None  # size of the palette (in bytes)
        self.PalType: "ILenum" = None  # the palette types below (0x0500 range)


    # The Fundamental Image struct
    @dataclass  # was a struct
    class ILimage:
        self.Width: "ILuint" = None  # the image's width
        self.Height: "ILuint" = None  # the image's height
        self.Depth: "ILuint" = None  # the image's depth
        self.Bpp: "ILubyte" = None  # bytes per pixel (now number of channels)
        self.Bpc: "ILubyte" = None  # bytes per channel
        self.Bps: "ILuint" = None  # bytes per scanline (components for IL)
        self.Data: "ILubyte" = None  # the image data
        self.SizeOfData: "ILuint" = None  # the total size of the data (in bytes)
        self.SizeOfPlane: "ILuint" = None  # SizeOfData in a 2d image, size of each plane slice in a 3d image (in bytes)
        self.Format: "ILenum" = None  # image format (in IL enum style)
        self.Type: "ILenum" = None  # image type (in IL enum style)
        self.Origin: "ILenum" = None  # origin of the image
        self.Pal: "ILpal" = None  # palette details
        self.Duration: "ILuint" = None  # length of the time to display this "frame"
        self.CubeFlags: "ILenum" = None  # cube map flags for sides present in chain
        struct ILimage* Mipmaps  # mipmapped versions of this image terminated by a NULL - usu. NULL
        struct ILimage* Next  # next image in the chain - usu. NULL
        struct ILimage* Layers  # subsequent layers in the chain - usu. NULL
        #	ILuint          NumNext;     // number of images following this one (0 when not parent). These are calculated on request
        #	ILuint	        NumMips;     // number of mipmaps (0 when not parent)
        #	ILuint          NumLayers;   // number of layers (0 when not parent)
        self.AnimList: "ILuint" = None  # animation list
        self.AnimSize: "ILuint" = None  # animation list size
        self.Profile: "ILvoid" = None  # colour profile
        self.ProfileSize: "ILuint" = None  # colour profile size
        ILuint OffX, OffY  # offset of the image
        self.DxtcData: "ILubyte" = None  # compressed data
        self.DxtcFormat: "ILenum" = None  # compressed data format
        self.DxtcSize: "ILuint" = None  # compressed data size


    # Memory functions
    ILAPI ILvoid* ILAPIENTRY ialloc(ILuint Size)
    ILAPI ILvoid ILAPIENTRY ifree(ILvoid *Ptr)
    ILAPI ILvoid* ILAPIENTRY icalloc(ILuint Size, ILuint Num)
    # #ifdef ALTIVEC_GCC
    ILAPI ILvoid* ILAPIENTRY ivec_align_buffer(ILvoid *buffer, ILuint size)
    # #endif

    # Internal library functions in IL
    ILAPI ILimage* ILAPIENTRY ilGetCurImage(ILvoid)
    ILAPI ILvoid ILAPIENTRY ilSetCurImage(ILimage *Image)
    ILAPI ILvoid ILAPIENTRY ilSetError(ILenum Error)
    ILAPI ILvoid ILAPIENTRY ilSetPal(ILpal *Pal)

    #
    # Utility functions
    #
    ILAPI ILubyte ILAPIENTRY ilGetBppFormat(ILenum Format)
    ILAPI ILenum ILAPIENTRY ilGetFormatBpp(ILubyte Bpp)
    ILAPI ILubyte ILAPIENTRY ilGetBpcType(ILenum Type)
    ILAPI ILenum ILAPIENTRY ilGetTypeBpc(ILubyte Bpc)
    ILAPI ILubyte ILAPIENTRY ilGetBppPal(ILenum PalType)
    ILAPI ILenum ILAPIENTRY ilGetPalBaseType(ILenum PalType)
    ILAPI ILuint ILAPIENTRY ilNextPower2(ILuint Num)
    ILAPI ILenum ILAPIENTRY ilTypeFromExt(const ILstring FileName)
    ILAPI ILvoid ILAPIENTRY ilReplaceCurImage(ILimage *Image)
    ILAPI ILvoid ILAPIENTRY iMemSwap( ILubyte *, ILubyte *, const ILuint )

    #
    # Image functions
    #
    ILAPI ILvoid ILAPIENTRY iBindImageTemp (ILvoid)
    ILAPI ILboolean ILAPIENTRY ilClearImage_ (ILimage *Image)
    ILAPI ILvoid ILAPIENTRY ilCloseImage (ILimage *Image)
    ILAPI ILvoid ILAPIENTRY ilClosePal (ILpal *Palette)
    ILAPI ILpal* ILAPIENTRY iCopyPal (ILvoid)
    ILAPI ILboolean ILAPIENTRY ilCopyImageAttr (ILimage *Dest, ILimage *Src)
    ILAPI ILimage* ILAPIENTRY ilCopyImage_ (ILimage *Src)
    ILAPI ILvoid ILAPIENTRY ilGetClear (ILvoid *Colours, ILenum Format, ILenum Type)
    ILAPI ILuint ILAPIENTRY ilGetCurName (ILvoid)
    ILAPI ILboolean ILAPIENTRY ilIsValidPal (ILpal *Palette)
    ILAPI ILimage* ILAPIENTRY ilNewImage (ILuint Width, ILuint Height, ILuint Depth, ILubyte Bpp, ILubyte Bpc)
    ILAPI ILimage* ILAPIENTRY ilNewImageFull (ILuint Width, ILuint Height, ILuint Depth, ILubyte Bpp, ILenum Format, ILenum Type, ILvoid *Data)
    ILAPI ILboolean ILAPIENTRY ilInitImage (ILimage *Image, ILuint Width, ILuint Height, ILuint Depth, ILubyte Bpp, ILenum Format, ILenum Type, ILvoid *Data)
    ILAPI ILboolean ILAPIENTRY ilResizeImage (ILimage *Image, ILuint Width, ILuint Height, ILuint Depth, ILubyte Bpp, ILubyte Bpc)
    ILAPI ILboolean ILAPIENTRY ilTexImage_ (ILimage *Image, ILuint Width, ILuint Height, ILuint Depth, ILubyte Bpp, ILenum Format, ILenum Type, ILvoid *Data)
    ILAPI ILboolean ILAPIENTRY ilTexSubImage_ (ILimage *Image, ILvoid *Data)
    ILAPI ILvoid* ILAPIENTRY ilConvertBuffer (ILuint SizeOfData, ILenum SrcFormat, ILenum DestFormat, ILenum SrcType, ILenum DestType, ILvoid *Buffer)
    ILAPI ILimage* ILAPIENTRY iConvertImage (ILimage *Image, ILenum DestFormat, ILenum DestType)
    ILAPI ILpal* ILAPIENTRY iConvertPal (ILpal *Pal, ILenum DestFormat)
    ILAPI ILubyte* ILAPIENTRY iGetFlipped (ILimage *Image)
    ILAPI ILboolean ILAPIENTRY iMirror()
    ILAPI ILvoid ILAPIENTRY iFlipBuffer( ILubyte *buff, ILuint depth, ILuint line_size, ILuint line_num )
    ILubyte *iFlipNewBuffer( ILubyte *buff, ILuint depth, ILuint line_size, ILuint line_num )
    ILAPI ILvoid ILAPIENTRY iGetIntegervImage(ILimage *Image, ILenum Mode, ILint *Param)

    # Internal library functions in ILU
    ILAPI ILimage* ILAPIENTRY iluRotate_(ILimage *Image, ILfloat Angle)
    ILAPI ILimage* ILAPIENTRY iluRotate3D_(ILimage *Image, ILfloat x, ILfloat y, ILfloat z, ILfloat Angle)
    ILAPI ILimage* ILAPIENTRY iluScale_(ILimage *Image, ILuint Width, ILuint Height, ILuint Depth)

    # #ifdef __cplusplus
# #endif

# #endif//IL_EXPORTS_H
