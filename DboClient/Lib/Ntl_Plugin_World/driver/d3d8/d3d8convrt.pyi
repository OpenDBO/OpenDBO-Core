# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/d3d8/d3d8convrt.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/d3d8/d3d8convrt.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : dlconvrt.h                                                    *
# *
# Purpose : Image <-> raster conversions                                  *
# *

# #ifndef DLCONVRT_H  (preprocessor? i barely know her)
DLCONVRT_H = True

#
# Includes

#
# Defines

#
# Global Types

#
# Globals

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Finding the MSB
    extern RwInt32 _rwD3D8FindMSB(RwInt32 num)

    # Raster <--> Image conversions
    extern RwBool _rwD3D8ImageGetFromRaster(void *imageIn, void *rasterIn, RwInt32 num)
    extern RwBool _rwD3D8RasterSetFromImage(void *rasterIn, void *image, RwInt32 flags)

    # Pixel conversions
    extern RwBool _rwD3D8RGBToPixel(void *pixel, void *col, RwInt32 format)
    extern RwBool _rwD3D8PixelToRGB(void *rgb, void *pixel, RwInt32 format)

    # Finding a suitable format for a raster based on an image
    extern RwBool _rwD3D8ImageFindRasterFormat(void *raster, void *image, RwInt32 flags)

    # Check and change if needed the width and height values
    extern void _rwD3D8CheckRasterSize(RwInt32 *width, RwInt32 *height, RwUInt32 rasterFlags)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* DLCONVRT_H */
