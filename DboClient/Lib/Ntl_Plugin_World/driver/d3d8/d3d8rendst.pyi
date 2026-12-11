# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/d3d8/d3d8rendst.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/d3d8/d3d8rendst.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D8rendst.h                                                    *
# *
# Purpose : Renderstates.                                                 *
# *

# #ifndef D3D8RENDST_H  (preprocessor? i barely know her)
D3D8RENDST_H = True

from batypes import *  # noqa: F403 (it is fine)
from baimmedi import *  # noqa: F403 (it is fine)

#
# Function prototypes

MAX_TEXTURE_STAGES = 8

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern void _rwD3D8RenderStateOpen(void)

    extern void _rwD3D8RenderStateReset(void)

    extern void _rwD3D8RenderStateFlushCache(void); /* need to be call before any Draw Primitive */

    extern RwBool _rwD3D8RWSetRasterStage(RwRaster *raster, RwUInt32 stage)
    extern RwRaster *_rwD3D8RWGetRasterStage(RwUInt32 stage)

    extern RwBool _rwD3D8RWSetRenderState(RwRenderState nState, void *pParam)
    extern RwBool _rwD3D8RWGetRenderState(RwRenderState nState, void *pParam)

    void: "extern" = None
    _rwD3D8SetTextureAnisotropyOffset(RwInt32 anisotTextureOffset)

    # Fast Render State Set functions
    extern RwBool _rwD3D8RenderStateTextureFilter(RwTextureFilterMode filterMode)

    extern RwBool _rwD3D8RenderStateTextureAddress(RwTextureAddressMode addressMode)
    extern RwBool _rwD3D8RenderStateTextureAddressU(RwTextureAddressMode addressMode)
    extern RwBool _rwD3D8RenderStateTextureAddressV(RwTextureAddressMode addressMode)

    extern RwBool _rwD3D8RenderStateVertexAlphaEnable(RwBool enable)
    extern RwBool _rwD3D8RenderStateIsVertexAlphaEnable(void)

    extern RwBool _rwD3D8RenderStateSrcBlend(RwBlendFunction srcBlend)
    extern RwBool _rwD3D8RenderStateDestBlend(RwBlendFunction dstBlend)

    extern RwBool _rwD3D8RenderStateStencilEnable(RwBool enable)

    extern RwBool _rwD3D8RenderStateStencilFail(RwStencilOperation operation)
    extern RwBool _rwD3D8RenderStateStencilZFail(RwStencilOperation operation)
    extern RwBool _rwD3D8RenderStateStencilPass(RwStencilOperation operation)

    extern RwBool _rwD3D8RenderStateStencilFunction(RwStencilFunction function)
    extern RwBool _rwD3D8RenderStateStencilFunctionRef(RwInt32 ref)
    extern RwBool _rwD3D8RenderStateStencilFunctionMask(RwInt32 mask)
    extern RwBool _rwD3D8RenderStateStencilFunctionWriteMask(RwInt32 writeMask)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* D3D8RENDST_H */
