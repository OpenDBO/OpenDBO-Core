# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/d3d8/effectPipesD3D8.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/d3d8/effectPipesD3D8.h` (131 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef EFFECTPIPESD3D8_H  (preprocessor? i barely know her)
EFFECTPIPESD3D8_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

# ===========================================================================
# --- Defines ---------------------------------------------------------------*
# ===========================================================================

MATFXD3D8ENVMAPGETDATA = lambda material, pass: None
&((*((rpMatFXMaterialData **) \ ((material) + \ MatFXMaterialDataOffset))).data[pass].data.envMap)

MATFXD3D8BUMPMAPGETDATA = lambda material: None
&((*((rpMatFXMaterialData **) \ ((material) + \ MatFXMaterialDataOffset))).data[rpSECONDPASS].data.bumpMap)

MATFXD3D8DUALGETDATA = lambda material: None
&((*((rpMatFXMaterialData **) \ ((material) + \ MatFXMaterialDataOffset))).data[rpSECONDPASS].data.dual)

MATFXD3D8UVANIMGETDATA = lambda material: None
&((*((rpMatFXMaterialData **) \ ((material) + \ MatFXMaterialDataOffset))).data[rpSECONDPASS].data.uvAnim)

MATFXD3D8DUALUVANIMGETDUALDATA = lambda material: None
&((*((rpMatFXMaterialData **) \ ((material) + \ MatFXMaterialDataOffset))).data[rpTHIRDPASS].data.dual)

# ===========================================================================
# --- Types -----------------------------------------------------------------*
# ===========================================================================
@dataclass  # was a struct
class MatFXDualData:
    self.texture: "RwTexture" = None
    self.srcBlendMode: "RwBlendFunction" = None
    self.dstBlendMode: "RwBlendFunction" = None

    # --- device specific ---

@dataclass  # was a struct
class MatFXBumpMapData:
    self.frame: "RwFrame" = None
    self.texture: "RwTexture" = None
    self.bumpTexture: "RwTexture" = None
    self.coef: "RwReal" = None
    self.invBumpWidth: "RwReal" = None
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # ===========================================================================
    # --- Public Global Functions -----------------------------------------------*
    # ===========================================================================

    # internal driver functions
    extern RwBool _rwD3D8TextureHasAlpha(const RwTexture *texture)

    extern RwBool _rwD3D8RasterIsCubeRaster(const RwRaster *raster)

    extern void _rwD3D8RenderStateFlushCache(void)

    extern RwBool _rwD3D8RenderStateVertexAlphaEnable(RwBool enable)
    extern RwBool _rwD3D8RenderStateIsVertexAlphaEnable(void)

    extern RwBool _rwD3D8RenderStateSrcBlend(RwBlendFunction srcBlend)
    extern RwBool _rwD3D8RenderStateDestBlend(RwBlendFunction dstBlend)

    # ===========================================================================
    # --- Public Global Variables -----------------------------------------------*
    # ===========================================================================

    # ===========================================================================
    # --- Functions -------------------------------------------------------------*
    # ===========================================================================

    void: "extern" = None
    _rwD3D8AtomicMatFXRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)

    void: "extern" = None
    _rpMatFXD3D8AtomicMatFXDefaultRender(RxD3D8InstanceData *instancedData, RwUInt32 flags, RwTexture *baseTexture)

    void: "extern" = None
    _rpMatFXD3D8AtomicMatFXRenderBlack(RxD3D8InstanceData *instancedData)

    void: "extern" = None
    _rpMatFXD3D8AtomicMatFXDualPassRender(RxD3D8InstanceData *instancedData, RwUInt32 flags, RwTexture *baseTexture, RwTexture *dualPassTexture)

    void: "extern" = None
    _rpMatFXD3D8AtomicMatFXEnvRender(RxD3D8InstanceData *instancedData, RwUInt32 flags, RwUInt32 pass, RwTexture *baseTexture, RwTexture *envMapTexture)

    void: "extern" = None
    _rpMatFXD3D8AtomicMatFXBumpMapRender(RxD3D8InstanceData *instancedData, RwUInt32 flags, RwTexture *baseTexture, RwTexture *bumpTexture, RwTexture *envMapTexture)

    RwBool: "extern" = None
    _rwD3D8MaterialMatFXHasBumpMap(const RpMaterial *material)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* EFFECTPIPESD3D8_H */
