# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpltmap/d3d8/pipes.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpltmap/d3d8/pipes.c` (1212 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   pipes.c                                                    -*
# -                                                                         -*
# -  Purpose :   D3D8 lightmap pipeline extension                           -*
# -                                                                         -*
# ===========================================================================

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpltmap import *  # noqa: F403 (it is fine)

from d3d8 import *  # noqa: F403 (it is fine)

# internal driver functions
def _rwD3D8RWSetRasterStage(raster, stage) -> "RwBool": ...

def _rwD3D8RenderStateVertexAlphaEnable(enable) -> "RwBool": ...
def _rwD3D8RenderStateIsVertexAlphaEnable() -> "RwBool": ...

def _rwD3D8RenderStateSrcBlend(srcBlend) -> "RwBool": ...
def _rwD3D8RenderStateDestBlend(dstBlend) -> "RwBool": ...

def _rwD3D8TextureHasAlpha(texture) -> "RwBool": ...
def _rwD3D8RasterRemoveAlphaFlag(raster) -> None: ...

def _rwD3D8RenderStateFlushCache() -> None: ...

_RwD3DDevice: "LPDIRECT3DDEVICE8" = None

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
VideoCardMaxTextureBlendStages = 0
VideoCardMaxTextures: "RwUInt32" = None

NeedToValidateTextureDiffuseAdd = True
VideoCardSupportsTextureDiffuseAdd = True

# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================

D3D8ATOMICPIPE = 0
D3D8SECTORPIPE = 1
D3D8NUMPIPES = 2

_rpLtMapPipeline = lambda _index: (_rpLtMapGlobals.platformPipes[_index])

# ===========================================================================
# --- Plugin Internal Platform-specific Functions ---------------------------*
# ===========================================================================

#
# _rpLtMapD3D8GetLightmap
static RwTexture *
_rpLtMapD3D8GetLightmap(void *object, RwUInt8 type)
    lightMap = None
    lightMapRaster = None

    RWFUNCTION(RWSTRING("_rpLtMapD3D8GetLightmap"))

    # Get the current object's lightmap
    if type == rpATOMIC:
        lightMap = RpLtMapAtomicGetLightMap(object)
    else:
        lightMap = RpLtMapWorldSectorGetLightMap(object)

    # Be sure that the lightmap don't use it's alpha channel
    lightMapRaster = RwTextureGetRaster(lightMap)
    _rwD3D8RasterRemoveAlphaFlag(lightMapRaster)

    RWRETURN(lightMap)

#
# _rpLtMapD3D8ApplyMaterialAlpha
void: "static" = None
_rpLtMapD3D8ApplyMaterialAlpha(const RwRGBA *color, RwTexture *baseTexture)
    d3d8Color: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpLtMapD3D8ApplyMaterialAlpha"))

    d3d8Color = ((color.alpha) << 24) |
    ((color.red) << 16) |
    ((color.green) << 8) |
    ((color.blue))

    RwD3D8SetRenderState(D3DRS_TEXTUREFACTOR, d3d8Color)

    if baseTexture and _rwD3D8TextureHasAlpha(baseTexture):
        RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
        RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
        RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)
    else:
        RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
        RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)

    RWRETURNVOID()

#
# _rpLtMapD3D8RenderOnlyBaseTexture
void: "static" = None
_rpLtMapD3D8RenderOnlyBaseTexture(RwResEntry *repEntry, RwUInt32 flags, RwBool lighting)
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    numMeshes: "RwInt32" = None
    lastVertexBuffer = (void *)0xffffffff

    RWFUNCTION(RWSTRING("_rpLtMapD3D8RenderOnlyBaseTexture"))

    # Get the instanced data
    resEntryHeader = (repEntry + 1)
    instancedData = (resEntryHeader + 1)

    RwD3D8SetPixelShader(0)
    RwD3D8SetVertexShader(instancedData.vertexShader)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes

    # Render
    while numMeshes -= 1:
        baseTexture = instancedData.material.texture

        # Set base texture
        RwD3D8SetTexture(baseTexture, 0)

        # Set blending params
        if instancedData.vertexAlpha or (0xFF != instancedData.material.color.alpha):
            if not _rwD3D8RenderStateIsVertexAlphaEnable():
                _rwD3D8RenderStateVertexAlphaEnable(True)
        else:
            if _rwD3D8RenderStateIsVertexAlphaEnable():
                _rwD3D8RenderStateVertexAlphaEnable(False)

        # Set lighting material
        if lighting:
            RwD3D8SetSurfaceProperties(instancedData.material.color, instancedData.material.surfaceProps, (flags & rxGEOMETRY_MODULATE))

            if instancedData.vertexAlpha:
                RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_COLOR1)
            else:
                RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_MATERIAL)
        else:
            if 0xFF != instancedData.material.color.alpha and not instancedData.vertexAlpha:
                _rpLtMapD3D8ApplyMaterialAlpha( &(instancedData.material.color), baseTexture)

        # Set the stream source
        if lastVertexBuffer != instancedData.vertexBuffer:
            RwD3D8SetStreamSource(0, instancedData.vertexBuffer, instancedData.stride)

            lastVertexBuffer = instancedData.vertexBuffer

        # Draw geometry
        if instancedData.indexBuffer != None:
            # Set Indices
            RwD3D8SetIndices(instancedData.indexBuffer, instancedData.baseIndex)

            # Draw the indexed primitive
            RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
        else:
            RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

        # Move onto the next instancedData
        instancedData += 1

    RWRETURNVOID()

#
# _rpLtMapD3D8RenderOnlyLightmap
void: "static" = None
_rpLtMapD3D8RenderOnlyLightmap(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags, RwBool lighting)
    lightMap: "RwTexture" = None
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    numMeshes: "RwInt32" = None
    lastVertexBuffer = (void *)0xffffffff

    RWFUNCTION(RWSTRING("_rpLtMapD3D8RenderOnlyLightmap"))

    # Set the lightmap
    lightMap = _rpLtMapD3D8GetLightmap(object, type)

    RwD3D8SetTexture(lightMap, 0)

    if lighting or (flags & rxGEOMETRY_PRELIT):
        RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_ADD)
        RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)
    else:
        RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
        RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

    RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 1)

    # Get the instanced data
    resEntryHeader = (repEntry + 1)
    instancedData = (resEntryHeader + 1)

    RwD3D8SetPixelShader(0)
    RwD3D8SetVertexShader(instancedData.vertexShader)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes

    # Render
    while numMeshes -= 1:
        # Set blending params
        if instancedData.vertexAlpha or (0xFF != instancedData.material.color.alpha):
            if not _rwD3D8RenderStateIsVertexAlphaEnable():
                _rwD3D8RenderStateVertexAlphaEnable(True)
        else:
            if _rwD3D8RenderStateIsVertexAlphaEnable():
                _rwD3D8RenderStateVertexAlphaEnable(False)

        # Set lighting material
        if lighting:
            RwD3D8SetSurfaceProperties(instancedData.material.color, instancedData.material.surfaceProps, (flags & rxGEOMETRY_MODULATE))

            if instancedData.vertexAlpha:
                RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_COLOR1)
            else:
                RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_MATERIAL)
        else:
            if 0xFF != instancedData.material.color.alpha and not instancedData.vertexAlpha:
                _rpLtMapD3D8ApplyMaterialAlpha( &(instancedData.material.color), None)

        # Set the stream source
        if lastVertexBuffer != instancedData.vertexBuffer:
            RwD3D8SetStreamSource(0, instancedData.vertexBuffer, instancedData.stride)

            lastVertexBuffer = instancedData.vertexBuffer

        # Draw geometry
        if instancedData.indexBuffer != None:
            # Set Indices
            RwD3D8SetIndices(instancedData.indexBuffer, instancedData.baseIndex)

            # Draw the indexed primitive
            RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
        else:
            RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

        # Move onto the next instancedData
        instancedData += 1

    RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)

    RWRETURNVOID()

#
# _rpLtMapD3D8RenderWithLightmap
void: "static" = None
_rpLtMapD3D8RenderWithLightmap(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)
    fogEnabled: "RwBool" = None
    fogColor: "RwUInt32" = None
    lightMap: "RwTexture" = None
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    numMeshes: "RwInt32" = None
    lastVertexBuffer = (void *)0xffffffff
    useDualPass = True

    RWFUNCTION(RWSTRING("_rpLtMapD3D8RenderWithLightmap"))

    # Check if fog is enabled
    RwD3D8GetRenderState(D3DRS_FOGENABLE, fogEnabled)

    if fogEnabled:
        RwD3D8GetRenderState(D3DRS_FOGCOLOR, fogColor)

    # Get the lightmap
    lightMap = _rpLtMapD3D8GetLightmap(object, type)

    # Get the instanced data
    resEntryHeader = (repEntry + 1)
    instancedData = (resEntryHeader + 1)

    # Set common data
    RwD3D8SetPixelShader(0)
    RwD3D8SetVertexShader(instancedData.vertexShader)

    _rwD3D8RenderStateVertexAlphaEnable(False)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes

    # Render
    while numMeshes -= 1:
        baseTexture = instancedData.material.texture

        RwD3D8SetTexture(baseTexture, 0)

        if VideoCardMaxTextures > 1:
            if (RwRasterGetFormat(RwTextureGetRaster(lightMap)) & rwRASTERFORMATPAL8) != 0 and baseTexture and (RwRasterGetFormat(RwTextureGetRaster(baseTexture)) & rwRASTERFORMATPAL8) != 0 and baseTexture != lightMap:
                # #if defined(RWDEBUG)  (preprocessor? i barely know her)
                done = False

                if not done:
                    buff = [None] * 256  # was RwChar[256]

                    rwsprintf(buff, "\n" "\tD3D8 is unable to use more than one palettized texture at a time.\n" "\tMulti-texture is not available, using multi-pass.\n" "\tCheck textures '%s' and '%s'.", baseTexture.name, lightMap.name)

                    RwDebugSendMessage(rwDEBUGMESSAGE, "LightMap plugin", buff)

                    done = True
                # #endif

                if not useDualPass:
                    _rwD3D8RWSetRasterStage(None, 1)

                    useDualPass = True
            else:
                if useDualPass:
                    RwD3D8SetTexture(lightMap, 1)

                    useDualPass = False

                if 0xFF != instancedData.material.color.alpha:
                    RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                    RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                else:
                    if baseTexture and _rwD3D8TextureHasAlpha(baseTexture):
                        RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                        RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                    else:
                        RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
        else:
            if not useDualPass:
                _rwD3D8RWSetRasterStage(None, 1)

                useDualPass = True

        # Check material alpha
        if 0xFF != instancedData.material.color.alpha:
            if not _rwD3D8RenderStateIsVertexAlphaEnable():
                _rwD3D8RenderStateVertexAlphaEnable(True)

            _rpLtMapD3D8ApplyMaterialAlpha( &(instancedData.material.color), baseTexture)
        else:
            if _rwD3D8RenderStateIsVertexAlphaEnable():
                _rwD3D8RenderStateVertexAlphaEnable(False)

        # Set the stream source
        if lastVertexBuffer != instancedData.vertexBuffer:
            RwD3D8SetStreamSource(0, instancedData.vertexBuffer, instancedData.stride)

            lastVertexBuffer = instancedData.vertexBuffer

        # Draw geometry
        if instancedData.indexBuffer != None:
            # Set Indices
            RwD3D8SetIndices(instancedData.indexBuffer, instancedData.baseIndex)

            # Draw the indexed primitive
            RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
        else:
            RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

        # Do we need dual pass
        if useDualPass:
            RwBlendFunction srcBlend, destBlend
            zWriteEnable: "RwBool" = None

            RwRenderStateGet(rwRENDERSTATESRCBLEND, (void *)&srcBlend)
            RwRenderStateGet(rwRENDERSTATEDESTBLEND, (void *)&destBlend)

            RwD3D8GetRenderState(D3DRS_ZWRITEENABLE, (void *)&zWriteEnable)
            RwD3D8SetRenderState(D3DRS_ZWRITEENABLE, False)

            RwD3D8SetTexture(lightMap, 0)

            RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

            RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 1)

            _rwD3D8RenderStateVertexAlphaEnable(True)
            _rwD3D8RenderStateSrcBlend(rwBLENDZERO)
            _rwD3D8RenderStateDestBlend(rwBLENDSRCCOLOR)

            # If fog enabled, use white color to emulate the correct result
            if fogEnabled:
                RwD3D8SetRenderState(D3DRS_FOGCOLOR, 0xffffffff)

            if instancedData.indexBuffer != None:
                RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
            else:
                RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

            if fogEnabled:
                RwD3D8SetRenderState(D3DRS_FOGCOLOR, fogColor)

            RwD3D8SetRenderState(D3DRS_ZWRITEENABLE, zWriteEnable)

            RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)

            _rwD3D8RenderStateVertexAlphaEnable(False)
            _rwD3D8RenderStateSrcBlend(srcBlend)
            _rwD3D8RenderStateDestBlend(destBlend)

        # Move onto the next instancedData
        instancedData += 1

    if not useDualPass:
        _rwD3D8RWSetRasterStage(None, 1)

    RWRETURNVOID()

#
# _rpLtMapD3D8RenderWithLightmapVertexColor
void: "static" = None
_rpLtMapD3D8RenderWithLightmapVertexColor(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags, RwBool lighting)
    fogEnabled: "RwBool" = None
    fogColor: "RwUInt32" = None
    lightMap: "RwTexture" = None
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    numMeshes: "RwInt32" = None
    lastVertexBuffer = (void *)0xffffffff
    useDualPass = True

    RWFUNCTION(RWSTRING("_rpLtMapD3D8RenderWithLightmapVertexColor"))

    # Check if fog is enabled
    RwD3D8GetRenderState(D3DRS_FOGENABLE, fogEnabled)

    if fogEnabled:
        RwD3D8GetRenderState(D3DRS_FOGCOLOR, fogColor)

    # Get the lightmap
    lightMap = _rpLtMapD3D8GetLightmap(object, type)

    # Get the instanced data
    resEntryHeader = (repEntry + 1)
    instancedData = (resEntryHeader + 1)

    RwD3D8SetPixelShader(0)
    RwD3D8SetVertexShader(instancedData.vertexShader)

    # Some old cards force you to use the diffuse channel in the last stage
    if NeedToValidateTextureDiffuseAdd:
        if VideoCardMaxTextureBlendStages <= 3:
            numPasses = 0
            baseTexture = instancedData.material.texture

            RwD3D8SetTexture(lightMap, 0)
            RwD3D8SetTexture(baseTexture, 1)

            RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_ADD)
            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

            RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 1)

            RwD3D8SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 0)

            # Set alpha channel
            if _rwD3D8RenderStateIsVertexAlphaEnable():
                RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

                if baseTexture and _rwD3D8TextureHasAlpha(baseTexture):
                    RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                    RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                    RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                else:
                    RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                    RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
            else:
                if baseTexture and _rwD3D8TextureHasAlpha(baseTexture):
                    # This needs to be forced here
                    _rwD3D8RenderStateVertexAlphaEnable(True)

                    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)

                    RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                    RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                else:
                    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
                    RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

            _rwD3D8RenderStateFlushCache()

            if FAILED(IDirect3DDevice8_ValidateDevice(_RwD3DDevice, (DWORD *)&numPasses)) or numPasses != 1:
                VideoCardSupportsTextureDiffuseAdd = False

                _rwD3D8RWSetRasterStage(None, 1)

                RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
                RwD3D8SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 1)
            else:
                VideoCardSupportsTextureDiffuseAdd = True

            useDualPass = (VideoCardSupportsTextureDiffuseAdd == False)
        else:
            VideoCardSupportsTextureDiffuseAdd = True

        NeedToValidateTextureDiffuseAdd = False

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes

    # Render
    while numMeshes -= 1:
        baseTexture = instancedData.material.texture

        # Set vertex bleding modes (must be sone here)
        if instancedData.vertexAlpha or (0xFF != instancedData.material.color.alpha):
            if not _rwD3D8RenderStateIsVertexAlphaEnable():
                _rwD3D8RenderStateVertexAlphaEnable(True)
        else:
            if _rwD3D8RenderStateIsVertexAlphaEnable():
                _rwD3D8RenderStateVertexAlphaEnable(False)

        # Set texture stages
        if VideoCardSupportsTextureDiffuseAdd:
            if (RwRasterGetFormat(RwTextureGetRaster(lightMap)) & rwRASTERFORMATPAL8) != 0 and baseTexture and (RwRasterGetFormat(RwTextureGetRaster(baseTexture)) & rwRASTERFORMATPAL8) != 0 and baseTexture != lightMap:
                # #if defined(RWDEBUG)
                done = False

                if not done:
                    buff = [None] * 256  # was RwChar[256]

                    rwsprintf(buff, "\n" "\tD3D8 is unable to use more than one palettized texture at a time.\n" "\tMulti-texture is not available, using multi-pass.\n" "\tCheck textures '%s' and '%s'.", baseTexture.name, lightMap.name)

                    RwDebugSendMessage(rwDEBUGMESSAGE, "LightMap plugin", buff)

                    done = True
                # #endif

                RwD3D8SetTexture(baseTexture, 0)

                if not useDualPass:
                    _rwD3D8RWSetRasterStage(None, 1)

                    RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)

                    useDualPass = True
            else:
                if useDualPass:
                    RwD3D8SetTexture(lightMap, 0)

                    RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_ADD)
                    RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                    RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

                    RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 1)

                    RwD3D8SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 0)

                    useDualPass = False

                RwD3D8SetTexture(baseTexture, 1)

                # Set alpha channel
                if _rwD3D8RenderStateIsVertexAlphaEnable():
                    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

                    if baseTexture and _rwD3D8TextureHasAlpha(baseTexture):
                        RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                        RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                        RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                    else:
                        RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                        RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
                else:
                    if baseTexture and _rwD3D8TextureHasAlpha(baseTexture):
                        # This needs to be forced here
                        _rwD3D8RenderStateVertexAlphaEnable(True)

                        RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                        RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)

                        RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
                        RwD3D8SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                    else:
                        RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
                        RwD3D8SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
        else:
            RwD3D8SetTexture(baseTexture, 0)

        # Prepare dual pass
        if useDualPass:
            if lighting:
                RwD3D8SetRenderState(D3DRS_LIGHTING, False)

            RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

            if 0xFF != instancedData.material.color.alpha and not instancedData.vertexAlpha:
                _rpLtMapD3D8ApplyMaterialAlpha( &(instancedData.material.color), baseTexture)

        # Set light material
        if lighting:
            RwD3D8SetSurfaceProperties(instancedData.material.color, instancedData.material.surfaceProps, (flags & rxGEOMETRY_MODULATE))

            if instancedData.vertexAlpha:
                RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_COLOR1)
            else:
                RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_MATERIAL)

        # Set the stream source
        if lastVertexBuffer != instancedData.vertexBuffer:
            RwD3D8SetStreamSource(0, instancedData.vertexBuffer, instancedData.stride)

            lastVertexBuffer = instancedData.vertexBuffer

        # Draw geometry
        if instancedData.indexBuffer != None:
            # Set Indices
            RwD3D8SetIndices(instancedData.indexBuffer, instancedData.baseIndex)

            # Draw the indexed primitive
            RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
        else:
            RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

        # Do we need dual pass
        if useDualPass:
            RwBlendFunction srcBlend, destBlend
            zWriteEnable: "RwBool" = None

            RwRenderStateGet(rwRENDERSTATESRCBLEND, (void *)&srcBlend)
            RwRenderStateGet(rwRENDERSTATEDESTBLEND, (void *)&destBlend)

            RwD3D8GetRenderState(D3DRS_ZWRITEENABLE, (void *)&zWriteEnable)
            RwD3D8SetRenderState(D3DRS_ZWRITEENABLE, False)

            if lighting:
                RwD3D8SetRenderState(D3DRS_LIGHTING, True)

            RwD3D8SetTexture(lightMap, 0)

            RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_ADD)
            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

            RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 1)

            _rwD3D8RenderStateVertexAlphaEnable(True)
            _rwD3D8RenderStateSrcBlend(rwBLENDZERO)
            _rwD3D8RenderStateDestBlend(rwBLENDSRCCOLOR)

            # If fog enabled, use white color to emulate the correct result
            if fogEnabled:
                RwD3D8SetRenderState(D3DRS_FOGCOLOR, 0xffffffff)

            if instancedData.indexBuffer != None:
                RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
            else:
                RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

            if fogEnabled:
                RwD3D8SetRenderState(D3DRS_FOGCOLOR, fogColor)

            RwD3D8SetRenderState(D3DRS_ZWRITEENABLE, zWriteEnable)

            RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)

            _rwD3D8RenderStateSrcBlend(srcBlend)
            _rwD3D8RenderStateDestBlend(destBlend)

        # Move onto the next instancedData
        instancedData += 1

    _rwD3D8RWSetRasterStage(None, 1)

    RwD3D8SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D8SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 1)

    RWRETURNVOID()

#
# _rpLtMapD3D8PipeCreate
void: "static" = None
_rpLtMapD3D8Callback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)
    sector: "RpWorldSector" = None
    atomic: "RpAtomic" = None
    camera: "RwCamera" = None
    clipping = True
    lighting: "RwBool" = None

    RWFUNCTION(RWSTRING("_rpLtMapD3D8Callback"))

    # Set clipping
    camera = RwCameraGetCurrentCamera()
    RWASSERT(None != camera)
    if type == rpATOMIC:
        atomic = object
        if RwD3D8CameraIsSphereFullyInsideFrustum( camera, RpAtomicGetWorldBoundingSphere(atomic)):
            clipping = False
    else:
        sector = object
        if RwD3D8CameraIsBBoxFullyInsideFrustum( camera, RpWorldSectorGetBBox(sector)):
            clipping = False

        RWASSERT(type == rwSECTORATOMIC)

    RwD3D8SetRenderState(D3DRS_CLIPPING, clipping)

    # Get lighting state
    RwD3D8GetRenderState(D3DRS_LIGHTING, lighting)

    if lighting:
        if flags & rxGEOMETRY_PRELIT:
            # Emmisive color from the vertex colors
            RwD3D8SetRenderState(D3DRS_COLORVERTEX, True)
            RwD3D8SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_COLOR1)
        else:
            # Emmisive color from material, set to black in the submit node
            RwD3D8SetRenderState(D3DRS_COLORVERTEX, False)
            RwD3D8SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_MATERIAL)

    # Choose render function
    if _rpLtMapGlobals.renderStyle & rpLTMAPSTYLERENDERLIGHTMAP:
        if _rpLtMapGlobals.renderStyle & rpLTMAPSTYLERENDERBASE:
            if lighting or (flags & rxGEOMETRY_PRELIT) != 0:
                _rpLtMapD3D8RenderWithLightmapVertexColor(repEntry, object, type, flags, lighting)
            else:
                _rpLtMapD3D8RenderWithLightmap(repEntry, object, type, flags)
        else:
            _rpLtMapD3D8RenderOnlyLightmap(repEntry, object, type, flags, lighting)
    else:
        _rpLtMapD3D8RenderOnlyBaseTexture(repEntry, flags, lighting)

    RWRETURNVOID()

#
# _rpLtMapD3D8PipeCreate
static RxPipeline *
_rpLtMapD3D8PipeCreate(RwInt32 type)
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpLtMapD3D8PipeCreate"))

    pipe = RxPipelineCreate()
    if None != pipe:
        node: "RxPipelineNode" = None
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_LTMAPPLUGIN

        lpipe = RxPipelineLock(pipe)
        if None != lpipe:
            instanceNode: "RxNodeDefinition" = None

            # Get the appropriate instance node definition
            if type == rwSECTORATOMIC:
                instanceNode = RxNodeDefinitionGetD3D8WorldSectorAllInOne()
            else:
                instanceNode = RxNodeDefinitionGetD3D8AtomicAllInOne()
                RWASSERT(type == rpATOMIC)

            # Add the node to the pipeline
            lpipe = RxLockedPipeAddFragment(lpipe, None, instanceNode, None)
            RWASSERT(None != lpipe)

            # Unlock the pipeline
            lpipe = RxLockedPipeUnlock(lpipe)

            if None != lpipe:
                pipe = lpipe

                # Add our callback
                node = RxPipelineFindNodeByName(pipe, instanceNode.name, None, None)
                RxD3D8AllInOneSetRenderCallBack(node, _rpLtMapD3D8Callback)

                RWRETURN(pipe)
            RxPipelineDestroy(pipe)
        pipe = None

    RWRETURN(pipe)

#
# _rpLtMapGetPlatformAtomicPipeline
RxPipeline *
_rpLtMapGetPlatformAtomicPipeline(void)
    pipeline: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpLtMapGetPlatformAtomicPipeline"))
    RWASSERT(0 < _rpLtMapGlobals.module.numInstances)

    pipeline = _rpLtMapPipeline(D3D8ATOMICPIPE)

    RWRETURN(pipeline)

#
# _rpLtMapGetPlatformWorldSectorPipeline
RxPipeline *
_rpLtMapGetPlatformWorldSectorPipeline(void)
    pipeline: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpLtMapGetPlatformWorldSectorPipeline"))
    RWASSERT(0 < _rpLtMapGlobals.module.numInstances)

    pipeline = _rpLtMapPipeline(D3D8SECTORPIPE)

    RWRETURN(pipeline)

#
# _rpLtMapPlatformPipelinesDestroy
void
_rpLtMapPlatformPipelinesDestroy(void)
    RWFUNCTION(RWSTRING("_rpLtMapPlatformPipelinesDestroy"))

    if None != _rpLtMapPipeline(D3D8SECTORPIPE):
        RxPipelineDestroy(_rpLtMapPipeline(D3D8SECTORPIPE))
        _rpLtMapPipeline(D3D8SECTORPIPE) = None

    if None != _rpLtMapPipeline(D3D8ATOMICPIPE):
        RxPipelineDestroy(_rpLtMapPipeline(D3D8ATOMICPIPE))
        _rpLtMapPipeline(D3D8ATOMICPIPE) = None

    RWRETURNVOID()

#
# _rpLtMapPlatformPipelinesCreate
RwBool
_rpLtMapPlatformPipelinesCreate(void)
    RWFUNCTION(RWSTRING("_rpLtMapPlatformPipelinesCreate"))

    RWASSERT(LTMAPMAXPIPES >= D3D8NUMPIPES)

    # D3D8 atomic lightmap pipeline
    _rpLtMapPipeline(D3D8ATOMICPIPE) = _rpLtMapD3D8PipeCreate(rpATOMIC)
    RWASSERT(None != _rpLtMapPipeline(D3D8ATOMICPIPE))

    # D3D8 sector lightmap pipeline.
    _rpLtMapPipeline(D3D8SECTORPIPE) = _rpLtMapD3D8PipeCreate(rwSECTORATOMIC)
    RWASSERT(None != _rpLtMapPipeline(D3D8SECTORPIPE))

    if (None == _rpLtMapPipeline(D3D8ATOMICPIPE)) or (None == _rpLtMapPipeline(D3D8SECTORPIPE)):
        _rpLtMapPlatformPipelinesDestroy()
        RWRETURN(False)

    #
    # Get some video card capabilities
    VideoCardMaxTextureBlendStages = (RwD3D8GetCaps()).MaxTextureBlendStages
    VideoCardMaxTextures = (RwD3D8GetCaps()).MaxSimultaneousTextures

    RWRETURN(True)
