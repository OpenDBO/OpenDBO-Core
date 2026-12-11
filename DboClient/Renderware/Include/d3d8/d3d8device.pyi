# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/d3d8/d3d8device.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/d3d8/d3d8device.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : d3d8device.h                                                    *
# *
# Purpose : d3d8 device header                                            *
# *

# #ifndef D3D8DEVICE_H  (preprocessor? i barely know her)
D3D8DEVICE_H = True

#
# Includes

import d3d8  # surely this is on PyPI

#
# Defines

MINZBUFFERVALUE = 0.0
MAXZBUFFERVALUE = 1.0

#
# Global Types

_rwD3D8AdapterInformation = struct _rwD3D8AdapterInformation
@dataclass  # was a struct
class _rwD3D8AdapterInformation:
    self.name = [None] * MAX_DEVICE_IDENTIFIER_STRING  # was RwChar[MAX_DEVICE_IDENTIFIER_STRING]
    self.modeCount: "RwInt32" = None
    self.mode: "D3DDISPLAYMODE" = None
    self.displayDepth: "RwInt32" = None
    self.flags: "RwInt32" = None

WindowHandle: "HWND" = None
AmbientSaturated: "RwRGBAReal" = None
Present: "D3DPRESENT_PARAMETERS" = None
_RwD3D8AdapterInformation: "_rwD3D8AdapterInformation" = None
_RwD3D8DepthStencilSurface: "LPDIRECT3DSURFACE8" = None
_RwD3D8DeviceCaps: "D3DCAPS8" = None
_RwD3D8RenderSurface: "LPDIRECT3DSURFACE8" = None
_RwD3D8ZBufferDepth: "RwInt32" = None
_RwD3DDevice: "LPDIRECT3DDEVICE8" = None

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # #if defined(RWDEBUG)

    extern HRESULT _rwD3D8CheckError(HRESULT hr, const RwChar *function, const RwChar *file, RwUInt32 line)

    DXCHECK = lambda fn: (_rwD3D8CheckError(fn, #fn, __FILE__, __LINE__))

    # #else
    DXCHECK = lambda fn: (fn)
    # #endif


    extern RwBool _rwD3D8BeginScene(void)

    extern RwBool _rwD3D8CameraClear(void *camera, void *color, RwInt32 clearFlags)
    extern RwBool _rwD3D8CameraBeginUpdate(void *out, void *cameraIn, RwInt32 in)
    extern RwBool _rwD3D8CameraEndUpdate(void *out, void *inOut, RwInt32 nIn)
    extern RwBool _rwD3D8RasterShowRaster(void *out, void *inOut, RwInt32 flags)

    extern RwBool _rwD3D8CheckValidZBufferFormat(RwInt32 format)
    extern RwBool _rwD3D8CheckValidTextureFormat(RwInt32 format)
    extern RwBool _rwD3D8CheckValidCameraTextureFormat(RwInt32 format)
    extern RwBool _rwD3D8CheckValidCubeTextureFormat(RwInt32 format)
    extern RwBool _rwD3D8CheckValidCameraCubeTextureFormat(RwInt32 format)

    extern RwBool _rwD3D8ForceLight(RwInt32 index, const void *light)

    extern RwBool _rwD3D8LightsEqual(const D3DLIGHT8 *light0, const D3DLIGHT8 *light1)
    extern RwUInt32 _rwD3D8FindSimilarLight(const void *light); /* returns 0xffffffff on failure */

    extern RwBool _rwD3D8IndexBuffer32bitsCreate(RwUInt32 numIndices, void **indexBuffer)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* D3D8DEVICE_H */
