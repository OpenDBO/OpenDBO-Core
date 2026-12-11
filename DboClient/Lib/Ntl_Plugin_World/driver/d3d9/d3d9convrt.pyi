# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/d3d9/d3d9convrt.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/d3d9/d3d9convrt.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : d3d9convrt.h                                                  *
# *
# Purpose : Image <-> raster conversions                                  *
# *

# #ifndef D3D9CONVRT_H  (preprocessor? i barely know her)
D3D9CONVRT_H = True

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
    extern RwInt32 _rwD3D9FindMSB(RwInt32 num)

    # Raster <--> Image conversions
    extern RwBool _rwD3D9ImageGetFromRaster(void *imageIn, void *rasterIn, RwInt32 num)
    extern RwBool _rwD3D9RasterSetFromImage(void *rasterIn, void *image, RwInt32 flags)

    # Pixel conversions
    extern RwBool _rwD3D9RGBToPixel(void *pixel, void *col, RwInt32 format)
    extern RwBool _rwD3D9PixelToRGB(void *rgb, void *pixel, RwInt32 format)

    # Finding a suitable format for a raster based on an image
    extern RwUInt32 _rwD3D9ImageFindFormat(RwImage *image)
    extern RwBool _rwD3D9ImageFindRasterFormat(void *raster, void *image, RwInt32 flags)

    # Check and change if needed the width and height values
    extern void _rwD3D9CheckRasterSize(RwInt32 *width, RwInt32 *height, RwUInt32 rasterFlags)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* D3D9CONVRT_H */
