# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmap/image.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtltmap/image.h` (86 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   image.c                                                    -*
# -                                                                         -*
# -  Purpose :   RtLtMap toolkit                                            -*
# -                                                                         -*
# ===========================================================================

# #ifndef IMAGE_H  (preprocessor? i barely know her)
IMAGE_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

# Needed for memset
from string import *  # noqa: F403 (it is fine)

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rprandom import *  # noqa: F403 (it is fine)

from rpcollis import *  # noqa: F403 (it is fine)
from rtbary import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rppvs import *  # noqa: F403 (it is fine)
# We need to use the non-INCGEN-d version of rpltmap.h
from rpltmap import *  # noqa: F403 (it is fine)
from rtltmap import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================


# ===========================================================================
# --- Local defines ---------------------------------------------------------*
# ===========================================================================


# ===========================================================================
# --- Toolkit SPI Functions -------------------------------------------------*
# ===========================================================================

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    RwBool: "extern" = None
    _rtLtMapLightMapImageSetFromTexture(RwTexture *lightMap, RwImage *image, rpLtMapSampleMap *sampleMap)

    RwBool: "extern" = None
    _rtLtMapTextureSetFromLightMapImage(RwTexture *lightMap, RwImage *image, rpLtMapSampleMap *sampleMap)

    extern RwTexture *
    _rtLtMapDilate(RwTexture *lightMap, rpLtMapSampleMap *sampleMap)

    RwBool: "extern" = None
    _rtLtMapLightMapClear(RwTexture *lightMap, RwRGBA *colour, rpLtMapSampleMap *sampleMap)

    # #if (defined(SHOWLIGHTMAPUSAGE))

    void: "extern" = None
    ImageRectClear(RwImage *image, RwRect *rect, RwRGBA colour)

    void: "extern" = None
    RasterRectClear(RwRaster *raster, RwRect *rect, RwRGBA colour)

    # #endif

    # #ifdef __cplusplus
# #endif /* __cplusplus */


# #endif /* IMAGE_H */
