# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/DevIL/include/IL/ilu.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/DevIL/include/IL/ilu.h` (191 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#-----------------------------------------------------------------------------
#
# ImageLib Utility Sources
# Copyright (C) 2000-2002 by Denton Woods
# Last modified: 06/23/2002 <--Y2K Compliant! =]
#
# Filename: IL/ilu.h
#
# Description: The main include file for ILU
#
#-----------------------------------------------------------------------------


# #ifndef __ilu_h_  (preprocessor? i barely know her)
# #ifndef __ILU_H__

__ilu_h_ = True
__ILU_H__ = True

from il import *  # noqa: F403 (it is fine)

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif
    #
    # #ifdef _WIN32
    # #if defined(_MSC_VER) || defined(__BORLANDC__)
    # #ifndef IL_STATIC_LIB
    # #pragma comment(lib, "DevIL_DLL.lib")
    # #ifndef _IL_BUILD_LIBRARY
    # #pragma comment(lib, "DevILU_DLL.lib")
    # #endif
    # #else
    # #ifndef _IL_BUILD_LIBRARY
    # #ifdef  IL_DEBUG
    # #pragma comment(lib, "DevILU_DBG.lib")
    # #else
    # #pragma comment(lib, "DevILU.lib")
    # #endif//IL_DEBUG
    # #endif
    # #endif
    # #endif
    # #endif


    ILU_VERSION_1_6_7 = 1
    ILU_VERSION = 167


    ILU_FILTER = 0x2600
    ILU_NEAREST = 0x2601
    ILU_LINEAR = 0x2602
    ILU_BILINEAR = 0x2603
    ILU_SCALE_BOX = 0x2604
    ILU_SCALE_TRIANGLE = 0x2605
    ILU_SCALE_BELL = 0x2606
    ILU_SCALE_BSPLINE = 0x2607
    ILU_SCALE_LANCZOS3 = 0x2608
    ILU_SCALE_MITCHELL = 0x2609


    # Error types
    ILU_INVALID_ENUM = 0x0501
    ILU_OUT_OF_MEMORY = 0x0502
    ILU_INTERNAL_ERROR = 0x0504
    ILU_INVALID_VALUE = 0x0505
    ILU_ILLEGAL_OPERATION = 0x0506
    ILU_INVALID_PARAM = 0x0509


    # Values
    ILU_PLACEMENT = 0x0700
    ILU_LOWER_LEFT = 0x0701
    ILU_LOWER_RIGHT = 0x0702
    ILU_UPPER_LEFT = 0x0703
    ILU_UPPER_RIGHT = 0x0704
    ILU_CENTER = 0x0705
    ILU_CONVOLUTION_MATRIX = 0x0710
    ILU_VERSION_NUM = IL_VERSION_NUM
    ILU_VENDOR = IL_VENDOR


    # Filters
    #
    # #define ILU_FILTER_BLUR						0x0803
    # #define ILU_FILTER_GAUSSIAN_3x3				0x0804
    # #define ILU_FILTER_GAUSSIAN_5X5				0x0805
    # #define ILU_FILTER_EMBOSS1					0x0807
    # #define ILU_FILTER_EMBOSS2					0x0808
    # #define ILU_FILTER_LAPLACIAN1				0x080A
    # #define ILU_FILTER_LAPLACIAN2				0x080B
    # #define ILU_FILTER_LAPLACIAN3				0x080C
    # #define ILU_FILTER_LAPLACIAN4				0x080D
    # #define ILU_FILTER_SHARPEN1					0x080E
    # #define ILU_FILTER_SHARPEN2					0x080F
    # #define ILU_FILTER_SHARPEN3					0x0810


    @dataclass  # was a struct
    class ILinfo:
        self.Id: "ILuint" = None  # the image's id
        self.Data: "ILubyte" = None  # the image's data
        self.Width: "ILuint" = None  # the image's width
        self.Height: "ILuint" = None  # the image's height
        self.Depth: "ILuint" = None  # the image's depth
        self.Bpp: "ILubyte" = None  # bytes per pixel (not bits) of the image
        self.SizeOfData: "ILuint" = None  # the total size of the data (in bytes)
        self.Format: "ILenum" = None  # image format (in IL enum style)
        self.Type: "ILenum" = None  # image type (in IL enum style)
        self.Origin: "ILenum" = None  # origin of the image
        self.Palette: "ILubyte" = None  # the image's palette
        self.PalType: "ILenum" = None  # palette type
        self.PalSize: "ILuint" = None  # palette size
        self.CubeFlags: "ILenum" = None  # flags for what cube map sides are present
        self.NumNext: "ILuint" = None  # number of images following
        self.NumMips: "ILuint" = None  # number of mipmaps
        self.NumLayers: "ILuint" = None  # number of layers


    @dataclass  # was a struct
    class ILpointf:
        ILfloat x, y

    @dataclass  # was a struct
    class ILpointi:
        ILint x, y


    # ImageLib Utility Functions
    ILAPI ILboolean ILAPIENTRY iluAlienify(ILvoid)
    ILAPI ILboolean ILAPIENTRY iluBlurAvg(ILuint Iter)
    ILAPI ILboolean ILAPIENTRY iluBlurGaussian(ILuint Iter)
    ILAPI ILboolean ILAPIENTRY iluBuildMipmaps(ILvoid)
    ILAPI ILuint ILAPIENTRY iluColoursUsed(ILvoid)
    ILAPI ILboolean ILAPIENTRY iluCompareImage(ILuint Comp)
    ILAPI ILboolean ILAPIENTRY iluContrast(ILfloat Contrast)
    ILAPI ILboolean ILAPIENTRY iluCrop(ILuint XOff, ILuint YOff, ILuint ZOff, ILuint Width, ILuint Height, ILuint Depth)
    ILAPI ILvoid ILAPIENTRY iluDeleteImage(ILuint Id)
    ILAPI ILboolean ILAPIENTRY iluEdgeDetectE(ILvoid)
    ILAPI ILboolean ILAPIENTRY iluEdgeDetectP(ILvoid)
    ILAPI ILboolean ILAPIENTRY iluEdgeDetectS(ILvoid)
    ILAPI ILboolean ILAPIENTRY iluEmboss(ILvoid)
    ILAPI ILboolean ILAPIENTRY iluEnlargeCanvas(ILuint Width, ILuint Height, ILuint Depth)
    ILAPI ILboolean ILAPIENTRY iluEnlargeImage(ILfloat XDim, ILfloat YDim, ILfloat ZDim)
    ILAPI ILboolean ILAPIENTRY iluEqualize(ILvoid)
    ILAPI const ILstring ILAPIENTRY iluErrorString(ILenum Error)
    ILAPI ILboolean ILAPIENTRY iluFlipImage(ILvoid)
    ILAPI ILboolean ILAPIENTRY iluGammaCorrect(ILfloat Gamma)
    ILAPI ILuint ILAPIENTRY iluGenImage(ILvoid)
    ILAPI ILvoid ILAPIENTRY iluGetImageInfo(ILinfo *Info)
    ILAPI ILint ILAPIENTRY iluGetInteger(ILenum Mode)
    ILAPI ILvoid ILAPIENTRY iluGetIntegerv(ILenum Mode, ILint *Param)
    ILAPI const ILstring ILAPIENTRY iluGetString(ILenum StringName)
    ILAPI ILvoid ILAPIENTRY iluImageParameter(ILenum PName, ILenum Param)
    ILAPI ILvoid ILAPIENTRY iluInit(ILvoid)
    ILAPI ILboolean ILAPIENTRY iluInvertAlpha(ILvoid)
    ILAPI ILuint ILAPIENTRY iluLoadImage(const ILstring FileName)
    ILAPI ILboolean ILAPIENTRY iluMirror(ILvoid)
    ILAPI ILboolean ILAPIENTRY iluNegative(ILvoid)
    ILAPI ILboolean ILAPIENTRY iluNoisify(ILclampf Tolerance)
    ILAPI ILboolean ILAPIENTRY iluPixelize(ILuint PixSize)
    ILAPI ILvoid ILAPIENTRY iluRegionfv(ILpointf *Points, ILuint n)
    ILAPI ILvoid ILAPIENTRY iluRegioniv(ILpointi *Points, ILuint n)
    ILAPI ILboolean ILAPIENTRY iluReplaceColour(ILubyte Red, ILubyte Green, ILubyte Blue, ILfloat Tolerance)
    ILAPI ILboolean ILAPIENTRY iluRotate(ILfloat Angle)
    ILAPI ILboolean ILAPIENTRY iluRotate3D(ILfloat x, ILfloat y, ILfloat z, ILfloat Angle)
    ILAPI ILboolean ILAPIENTRY iluSaturate1f(ILfloat Saturation)
    ILAPI ILboolean ILAPIENTRY iluSaturate4f(ILfloat r, ILfloat g, ILfloat b, ILfloat Saturation)
    ILAPI ILboolean ILAPIENTRY iluScale(ILuint Width, ILuint Height, ILuint Depth)
    ILAPI ILboolean ILAPIENTRY iluScaleColours(ILfloat r, ILfloat g, ILfloat b)
    ILAPI ILboolean ILAPIENTRY iluSharpen(ILfloat Factor, ILuint Iter)
    ILAPI ILboolean ILAPIENTRY iluSwapColours(ILvoid)
    ILAPI ILboolean ILAPIENTRY iluWave(ILfloat Angle)

    iluColorsUsed = iluColoursUsed
    iluSwapColors = iluSwapColours
    iluReplaceColor = iluReplaceColour
    iluScaleColor = iluScaleColour

    # #ifdef __cplusplus
# #endif

# #endif // __ILU_H__
# #endif // __ilu_h_
