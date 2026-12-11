# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/d3d9/d3d9raster.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/d3d9/d3d9raster.h` (178 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D9raster.h                                                    *
# *
# Purpose : D3D9 raster header                                            *
# *

# #ifndef D3D9RASTER_H  (preprocessor? i barely know her)
D3D9RASTER_H = True

#
# Includes

import d3d9  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from baimmedi import *  # noqa: F403 (it is fine)

#
# Global Types
_rwD3D9Palette = struct _rwD3D9Palette
@dataclass  # was a struct
class _rwD3D9Palette:
    self.entries = [None] * 256  # was PALETTEENTRY[256]
    self.globalindex: "RwInt32" = None

LPSURFACE = LPDIRECT3DSURFACE9
LPTEXTURE = LPDIRECT3DTEXTURE9

_rwD3D9RasterExt = struct _rwD3D9RasterExt
@dataclass  # was a struct
class _rwD3D9RasterExt:
    self.texture: "LPTEXTURE" = None
    self.palette: "_rwD3D9Palette" = None
    self.alpha: "RwUInt8" = None
    /* This texture has alpha */
    RwUInt8 cube : 4
    /* This texture is a cube texture */
    RwUInt8 face : 4
    /* The active face of a cube texture */
    RwUInt8 automipmapgen : 4
    /* This texture uses automipmap generation */
    RwUInt8 compressed : 4
    /* This texture is compressed */
    self.lockedMipLevel: "RwUInt8" = None
    self.lockedSurface: "LPSURFACE" = None
    self.lockedRect: "D3DLOCKED_RECT" = None
    self.d3dFormat: "D3DFORMAT" = None
    /* D3D format */
    self.swapChain: "LPDIRECT3DSWAPCHAIN9" = None
    self.window: "HWND" = None

_rwD3D9RasterConvData = struct _rwD3D9RasterConvData
@dataclass  # was a struct
class _rwD3D9RasterConvData:
    self.format: "D3DFORMAT" = None
    self.depth: "RwUInt8" = None
    self.alpha: "RwUInt8" = None

_rwD3D9FormatInfo = struct _rwD3D9FormatInfo
@dataclass  # was a struct
class _rwD3D9FormatInfo:
    self.alpha: "RwUInt8" = None
    self.depth: "RwUInt8" = None
    self.rwFormat: "RwUInt16" = None

#
# Defines
RASTEREXTFROMRASTER = lambda raster: None
((((raster)) + _RwD3D9RasterExtOffset))

RASTEREXTFROMCONSTRASTER = lambda raster: None
((const _rwD3D9RasterExt *) \ (((raster)) + _RwD3D9RasterExtOffset))

FMT2TBL = lambda _p: (((_p) & rwRASTERFORMATPIXELFORMATMASK) >> 8)

#
# Global variables (across program)

_RwD3D9RasterExtOffset: "RwInt32" = None
/* Raster extension offset */

_rwRasterConvTable = [None] * 0  # was _rwD3D9RasterConvData[]

_rwD3D9PixelFormatInfo = [None] * 0  # was _rwD3D9FormatInfo[]

# #if defined(RWDEBUG)
NumVideoMemoryRasters: "RwUInt32" = None
NumNormalRasters: "RwUInt32" = None
NumTextureRasters: "RwUInt32" = None
NumCameraTextureRasters: "RwUInt32" = None
NumCameraRasters: "RwUInt32" = None
NumZBufferRasters: "RwUInt32" = None
# #endif /* defined(RWDEBUG) */

#
# Function prototypes
# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # Plugin Attach
    extern RwBool _rwD3D9RasterPluginAttach(void)

    # Open/Close
    extern void _rwD3D9RasterOpen(void)
    extern void _rwD3D9RasterClose(void)

    extern void _rxD3D9VideoMemoryRasterListRelease(void)
    extern RwBool _rxD3D9VideoMemoryRasterListRestore(void)

    extern RwBool _rwD3D9RasterHasAlpha(const RwRaster *raster)
    extern RwBool _rwD3D9TextureHasAlpha(const RwTexture *texture)
    extern void _rwD3D9RasterRemoveAlphaFlag(RwRaster *raster)

    extern RwBool _rwD3D9CubeRasterCreate(RwRaster *raster, RwUInt32 d3dformat, RwInt32 mipmapLevels)
    extern void _rwD3D9CubeRasterSelectFace(RwRaster *raster, RwUInt32 face)
    extern RwBool _rwD3D9RasterIsCubeRaster(const RwRaster *raster)

    # Locking and unlocking
    extern RwBool _rwD3D9RasterLock(void *pixelsIn, void *rasterIn, RwInt32 accessMode)
    extern RwBool _rwD3D9RasterUnlock(void *unused1, void *rasterIn, RwInt32 unused3)
    extern RwBool _rwD3D9RasterLockPalette(void *paletteInOut, void *rasterIn, RwInt32 accessMode)
    extern RwBool _rwD3D9RasterUnlockPalette(void *unused1, void *rasterIn, RwInt32 unused3)

    # Raster operations
    extern RwBool _rwD3D9RasterClear(void *unused1, void *unused2, RwInt32 packedColor)
    extern RwBool _rwD3D9RasterClearRect(void *unused1, void *rectIn, RwInt32 packedColor)
    extern RwBool _rwD3D9RasterRender(void *rasterIn, void *rectIn, RwInt32 unused3)
    extern RwBool _rwD3D9RasterRenderScaled(void *rasterIn, void *rectIn, RwInt32 flags)
    extern RwBool _rwD3D9RasterRenderFast(void *rasterIn, void *rectIn, RwInt32 flags)

    # Setting the context
    extern RwBool _rwD3D9SetRasterContext(void *unused1, void *rasIn, RwInt32 unused3)

    # Finding formats
    extern RwInt32 _rwD3D9FindCorrectRasterFormat(RwRasterType type, RwInt32 flags)

    extern RwBool _rwD3D9CheckRasterFormat(void *rasterIn, RwInt32 flags)

    # Creating and destroying
    extern RwBool _rwD3D9RasterCreate(void *unused1, void *rasterIn, RwInt32 flags)
    extern RwBool _rwD3D9RasterDestroy(void *unused1, void *raster, RwInt32 unused3)

    # Getting a rasters mip levels
    extern RwBool _rwD3D9RasterGetMipLevels(void *mipLevels, void *ras, RwInt32 unused3)

    extern RwBool _rwD3D9TextureSetRaster(void *unused1, void *unused2, RwInt32 unused3)
    extern RwBool _rwD3D9RasterSubRaster(void *rasterIn, void *parentRasterIn, RwInt32 unused3)

    # Checking functions
    extern RwBool _rwD3D9CheckValidZBufferFormat(RwInt32 format)
    extern RwBool _rwD3D9CheckValidTextureFormat(RwInt32 format)
    extern RwBool _rwD3D9CheckValidCameraTextureFormat(RwInt32 format)
    extern RwBool _rwD3D9CheckValidZBufferTextureFormat(RwInt32 format)
    extern RwBool _rwD3D9CheckValidCubeTextureFormat(RwInt32 format)
    #@{ Jaewon 20041108
    # 3d texture support
    extern RwBool _rwD3D9CheckValidVolumeTextureFormat(RwInt32 format)
    #@} Jaewon
    extern RwBool _rwD3D9CheckValidCameraCubeTextureFormat(RwInt32 format)

    extern RwBool _rwD3D9CheckAutoMipmapGenTextureFormat(RwInt32 format)
    extern RwBool _rwD3D9CheckAutoMipmapGenCameraTextureFormat(RwInt32 format)
    extern RwBool _rwD3D9CheckAutoMipmapGenCubeTextureFormat(RwInt32 format)
    extern RwBool _rwD3D9CheckAutoMipmapGenCameraCubeTextureFormat(RwInt32 format)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* D3D9RASTER_H */
