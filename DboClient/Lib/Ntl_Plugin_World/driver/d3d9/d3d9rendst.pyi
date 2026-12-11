# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/d3d9/d3d9rendst.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/d3d9/d3d9rendst.h` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : D3D9rendst.h                                                    *
# *
# Purpose : Renderstates.                                                 *
# *

# #ifndef D3D9RENDST_H  (preprocessor? i barely know her)
D3D9RENDST_H = True

from batypes import *  # noqa: F403 (it is fine)
from baimmedi import *  # noqa: F403 (it is fine)

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern void _rwD3D9RenderStateOpen(void)

    extern void _rwD3D9RenderStateReset(void)

    extern void _rwD3D9RenderStateFlushCache(void); /* need to be call before any Draw Primitive */

    extern RwBool _rwD3D9RWSetRasterStage(RwRaster *raster, RwUInt32 stage)
    extern RwRaster *_rwD3D9RWGetRasterStage(RwUInt32 stage)

    extern RwBool _rwD3D9RWSetRenderState(RwRenderState nState, void *pParam)
    extern RwBool _rwD3D9RWGetRenderState(RwRenderState nState, void *pParam)

    void: "extern" = None
    _rwD3D9SetTextureAnisotropyOffset(RwInt32 anisotTextureOffset)

    # Fast Render State Set functions
    extern RwBool _rwD3D9RenderStateTextureFilter(RwTextureFilterMode filterMode)

    extern RwBool _rwD3D9RenderStateTextureAddress(RwTextureAddressMode addressMode)
    extern RwBool _rwD3D9RenderStateTextureAddressU(RwTextureAddressMode addressMode)
    extern RwBool _rwD3D9RenderStateTextureAddressV(RwTextureAddressMode addressMode)

    extern RwBool _rwD3D9RenderStateVertexAlphaEnable(RwBool enable)
    extern RwBool _rwD3D9RenderStateIsVertexAlphaEnable(void)

    extern RwBool _rwD3D9RenderStateSrcBlend(RwBlendFunction srcBlend)
    extern RwBool _rwD3D9RenderStateDestBlend(RwBlendFunction dstBlend)

    extern RwBool _rwD3D9RenderStateStencilEnable(RwBool enable)

    extern RwBool _rwD3D9RenderStateStencilFail(RwStencilOperation operation)
    extern RwBool _rwD3D9RenderStateStencilZFail(RwStencilOperation operation)
    extern RwBool _rwD3D9RenderStateStencilPass(RwStencilOperation operation)

    extern RwBool _rwD3D9RenderStateStencilFunction(RwStencilFunction function)
    extern RwBool _rwD3D9RenderStateStencilFunctionRef(RwInt32 ref)
    extern RwBool _rwD3D9RenderStateStencilFunctionMask(RwInt32 mask)
    extern RwBool _rwD3D9RenderStateStencilFunctionWriteMask(RwInt32 writeMask)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* D3D9RENDST_H */
