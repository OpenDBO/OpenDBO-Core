# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/d3d8/d3d8raster.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/d3d8/d3d8raster.h` (144 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D8raster.h                                                    *
# *
# Purpose : D3D8 raster header                                            *
# *

# #ifndef D3D8RASTER_H  (preprocessor? i barely know her)
D3D8RASTER_H = True

#
# Includes

import d3d8  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from baimmedi import *  # noqa: F403 (it is fine)

#
# Global Types
_rwD3D8Palette = struct _rwD3D8Palette
@dataclass  # was a struct
class _rwD3D8Palette:
    self.entries = [None] * 256  # was PALETTEENTRY[256]
    self.globalindex: "RwInt32" = None

LPSURFACE = LPDIRECT3DSURFACE8
LPTEXTURE = LPDIRECT3DTEXTURE8

_rwD3D8RasterExt = struct _rwD3D8RasterExt
@dataclass  # was a struct
class _rwD3D8RasterExt:
    self.texture: "LPTEXTURE" = None
    self.palette: "_rwD3D8Palette" = None
    self.alpha: "RwUInt8" = None
    /* This texture has alpha */
    self.cube: "RwUInt8" = None
    /* This texture is a cube texture */
    self.face: "RwUInt8" = None
    /* The face of a cube texture */
    self.pad: "RwUInt8" = None
    self.lockedSurface: "LPSURFACE" = None
    self.lockedRect: "D3DLOCKED_RECT" = None
    self.lockedMipLevel: "RwUInt32" = None
    self.dxtFormat: "RwUInt32" = None
    /* DXT format */
    self.window: "HWND" = None
    self.swapChain: "LPDIRECT3DSWAPCHAIN8" = None

_rwRasterConvData = struct _rwRasterConvData
@dataclass  # was a struct
class _rwRasterConvData:
    self.format: "D3DFORMAT" = None
    self.depth: "RwUInt8" = None
    self.alpha: "RwUInt8" = None

#
# Defines
RASTEREXTFROMRASTER = lambda raster: None
((((raster)) + _RwD3D8RasterExtOffset))

RASTEREXTFROMCONSTRASTER = lambda raster: None
((const _rwD3D8RasterExt *) \ (((raster)) + _RwD3D8RasterExtOffset))

FMT2TBL = lambda _p: (((_p) & rwRASTERFORMATPIXELFORMATMASK) >> 8)

NUMPIXELFORMATS = 11

#
# Global variables (across program)

_RwD3D8RasterExtOffset: "RwInt32" = None
/* Raster extension offset */

_rwRasterConvTable = [None] * NUMPIXELFORMATS  # was _rwRasterConvData[NUMPIXELFORMATS]

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Plugin Attach
    extern RwBool _rwD3D8RasterPluginAttach(void)

    # Open/Close
    extern void _rwD3D8RasterOpen(void)
    extern void _rwD3D8RasterClose(void)

    extern void _rxD3D8VideoMemoryRasterListRelease(void)
    extern RwBool _rxD3D8VideoMemoryRasterListRestore(void)

    extern RwBool _rwD3D8RasterHasAlpha(const RwRaster *raster)
    extern RwBool _rwD3D8TextureHasAlpha(const RwTexture *texture)
    extern void _rwD3D8RasterRemoveAlphaFlag(RwRaster *raster)

    extern RwBool _rwD3D8CubeRasterCreate(RwRaster *raster, RwUInt32 d3dformat, RwInt32 mipmapLevels)
    extern void _rwD3D8CubeRasterSelectFace(RwRaster *raster, RwUInt32 face)
    extern RwBool _rwD3D8RasterIsCubeRaster(const RwRaster *raster)

    # Locking and unlocking
    extern RwBool _rwD3D8RasterLock(void *pixelsIn, void *rasterIn, RwInt32 accessMode)
    extern RwBool _rwD3D8RasterUnlock(void *unused1, void *rasterIn, RwInt32 unused3)
    extern RwBool _rwD3D8RasterLockPalette(void *paletteInOut, void *rasterIn, RwInt32 accessMode)
    extern RwBool _rwD3D8RasterUnlockPalette(void *unused1, void *rasterIn, RwInt32 unused3)

    # Raster operations
    extern RwBool _rwD3D8RasterClear(void *unused1, void *unused2, RwInt32 packedColor)
    extern RwBool _rwD3D8RasterClearRect(void *unused1, void *rectIn, RwInt32 packedColor)
    extern RwBool _rwD3D8RasterRender(void *rasterIn, void *rectIn, RwInt32 unused3)
    extern RwBool _rwD3D8RasterRenderScaled(void *rasterIn, void *rectIn, RwInt32 flags)
    extern RwBool _rwD3D8RasterRenderFast(void *rasterIn, void *rectIn, RwInt32 flags)

    # Setting the context
    extern RwBool _rwD3D8SetRasterContext(void *unused1, void *rasIn, RwInt32 unused3)

    # Finding formats
    extern RwInt32 _rwD3D8FindCorrectRasterFormat(RwRasterType type, RwInt32 flags)

    extern RwBool _rwD3D8CheckRasterFormat(void *rasterIn, RwInt32 flags)

    # Creating and destroying
    extern RwBool _rwD3D8RasterCreate(void *unused1, void *rasterIn, RwInt32 flags)
    extern RwBool _rwD3D8RasterDestroy(void *unused1, void *raster, RwInt32 unused3)

    # Getting a rasters mip levels
    extern RwBool _rwD3D8RasterGetMipLevels(void *mipLevels, void *ras, RwInt32 unused3)

    extern RwBool _rwD3D8TextureSetRaster(void *unused1, void *unused2, RwInt32 unused3)
    extern RwBool _rwD3D8RasterSubRaster(void *rasterIn, void *parentRasterIn, RwInt32 unused3)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* D3D8RASTER_H */
