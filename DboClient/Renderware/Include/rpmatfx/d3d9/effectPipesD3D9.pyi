# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpmatfx/d3d9/effectPipesD3D9.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpmatfx/d3d9/effectPipesD3D9.h` (162 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef EFFECTPIPESD3D9_H  (preprocessor? i barely know her)
EFFECTPIPESD3D9_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

# ===========================================================================
# --- Defines ---------------------------------------------------------------*
# ===========================================================================

MATFXD3D9ENVMAPGETDATA = lambda material, pass: None
&((*((rpMatFXMaterialData **) \ ((material) + \ MatFXMaterialDataOffset))).data[pass].data.envMap)

MATFXD3D9BUMPMAPGETDATA = lambda material: None
&((*((rpMatFXMaterialData **) \ ((material) + \ MatFXMaterialDataOffset))).data[rpSECONDPASS].data.bumpMap)

MATFXD3D9DUALGETDATA = lambda material: None
&((*((rpMatFXMaterialData **) \ ((material) + \ MatFXMaterialDataOffset))).data[rpSECONDPASS].data.dual)

MATFXD3D9UVANIMGETDATA = lambda material: None
&((*((rpMatFXMaterialData **) \ ((material) + \ MatFXMaterialDataOffset))).data[rpSECONDPASS].data.uvAnim)

MATFXD3D9DUALUVANIMGETDUALDATA = lambda material: None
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
    extern RwBool _rwD3D9TextureHasAlpha(const RwTexture *texture)

    extern RwBool _rwD3D9RasterIsCubeRaster(const RwRaster *raster)

    extern void _rwD3D9RenderStateFlushCache(void)

    extern RwBool _rwD3D9RenderStateVertexAlphaEnable(RwBool enable)
    extern RwBool _rwD3D9RenderStateIsVertexAlphaEnable(void)

    extern RwBool _rwD3D9RenderStateSrcBlend(RwBlendFunction srcBlend)
    extern RwBool _rwD3D9RenderStateDestBlend(RwBlendFunction dstBlend)

    # ===========================================================================
    # --- Public Global Variables -----------------------------------------------*
    # ===========================================================================

    # ===========================================================================
    # --- Functions -------------------------------------------------------------*
    # ===========================================================================

    void: "extern" = None
    _rwD3D9AtomicMatFXRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)

    void: "extern" = None
    _rpMatFXD3D9AtomicMatFXDefaultRender(RxD3D9ResEntryHeader *resEntryHeader, RxD3D9InstanceData *instancedData, RwUInt32 flags, RwTexture *baseTexture)

    void: "extern" = None
    _rpMatFXD3D9AtomicMatFXRenderBlack(RxD3D9ResEntryHeader *resEntryHeader, RxD3D9InstanceData *instancedData)

    void: "extern" = None
    _rpMatFXD3D9AtomicMatFXDualPassRender(RxD3D9ResEntryHeader *resEntryHeader, RxD3D9InstanceData *instancedData, RwUInt32 flags, RwTexture *baseTexture, RwTexture *dualPassTexture)

    void: "extern" = None
    _rpMatFXD3D9AtomicMatFXEnvRender(RxD3D9ResEntryHeader *resEntryHeader, RxD3D9InstanceData *instancedData, RwUInt32 flags, RwUInt32 pass, RwTexture *baseTexture, RwTexture *envMapTexture)

    void: "extern" = None
    _rpMatFXD3D9AtomicMatFXBumpMapRender(RxD3D9ResEntryHeader *resEntryHeader, RxD3D9InstanceData *instancedData, RwUInt32 flags, RwTexture *baseTexture, RwTexture *bumpTexture, RwTexture *envMapTexture)

    RwBool: "extern" = None
    _rwD3D9MaterialMatFXHasBumpMap(const RpMaterial *material)

    # Vertex shader pipeline

    void: "extern" = None
    _rpMatFXD3D9VertexShaderAtomicEnvRender(RxD3D9ResEntryHeader *resEntryHeader, RxD3D9InstanceData *instancedData, RwTexture *baseTexture, RwTexture *envMapTexture, const _rpD3D9VertexShaderDescriptor *desc)

    void: "extern" = None
    _rpMatFXD3D9VertexShaderAtomicDualRender(RxD3D9ResEntryHeader *resEntryHeader, RxD3D9InstanceData *instancedData, RwTexture *baseTexture, RwTexture *dualPassTexture, const _rpD3D9VertexShaderDescriptor *desc, const _rpD3D9VertexShaderDispatchDescriptor *dispatch)

    void: "extern" = None
    _rpMatFXD3D9VertexShaderAtomicBumpMapRender(RxD3D9ResEntryHeader *resEntryHeader, RxD3D9InstanceData *instancedData, RwTexture *baseTexture, RwTexture *bumpTexture, RwTexture *envMapTexture, const _rpD3D9VertexShaderDescriptor *desc, const _rpD3D9VertexShaderDispatchDescriptor *dispatch)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* EFFECTPIPESD3D9_H */
