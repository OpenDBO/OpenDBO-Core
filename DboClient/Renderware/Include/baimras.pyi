# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/baimras.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/baimras.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : baimras.h                                                     *
# *
# Purpose : Handling interface between images and rasters                 *
# *

# #ifndef RWIMRAS_H  (preprocessor? i barely know her)
RWIMRAS_H = True

#
# Includes

from baimage import *  # noqa: F403 (it is fine)
from baraster import *  # noqa: F403 (it is fine)

#
# Defines

#
# Global Types

# RWPUBLIC
#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Images from rasters
    extern RwImage *RwImageSetFromRaster(RwImage *image, RwRaster *raster)

    # Rasters from images
    extern RwRaster *RwRasterSetFromImage(RwRaster *raster, RwImage *image)

    # Read a raster
    extern RwRaster *RwRasterRead(const RwChar *filename)
    extern RwRaster *RwRasterReadMaskedRaster(const RwChar *filename, const RwChar *maskname)

    # Finding appropriate raster formats
    extern RwImage *RwImageFindRasterFormat(RwImage *ipImage,RwInt32 nRasterType, RwInt32 *npWidth,RwInt32 *npHeight, RwInt32 *npDepth,RwInt32 *npFormat)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RWIMAGE_H */
