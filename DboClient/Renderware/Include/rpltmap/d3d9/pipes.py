# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpltmap/d3d9/pipes.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpltmap/d3d9/pipes.c` (1426 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   pipes.c                                                    -*
# -                                                                         -*
# -  Purpose :   D3D9 lightmap pipeline extension                           -*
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

from d3d9 import *  # noqa: F403 (it is fine)

# internal driver functions
def _rwD3D9RWSetRasterStage(raster, stage) -> "RwBool": ...

def _rwD3D9RenderStateVertexAlphaEnable(enable) -> "RwBool": ...

def _rwD3D9RenderStateSrcBlend(srcBlend) -> "RwBool": ...
def _rwD3D9RenderStateDestBlend(dstBlend) -> "RwBool": ...

def _rwD3D9TextureHasAlpha(texture) -> "RwBool": ...
def _rwD3D9RasterRemoveAlphaFlag(raster) -> None: ...

def _rwD3D9RenderStateFlushCache() -> None: ...

_RwD3DDevice: "LPDIRECT3DDEVICE9" = None

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
VideoCardMaxTextures: "RwUInt32" = None
VideoCardSupportsPixelShaders = False

NeedToValidateTextureDiffuseAdd = True
VideoCardSupportsTextureDiffuseAdd = True

NeedToValidateTextureDiffuseAddModulate = True
VideoCardSupportsTextureDiffuseAddModulate = True

# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================

D3D9ATOMICPIPE = 0
D3D9SECTORPIPE = 1
D3D9NUMPIPES = 2

_rpLtMapPipeline = lambda _index: (_rpLtMapGlobals.platformPipes[_index])

# ===========================================================================
# --- Plugin Internal Platform-specific Functions ---------------------------*
# ===========================================================================

#
# _rpLtMapD3D9RenderOnlyBaseTexture
void: "static" = None
_rpLtMapD3D9RenderOnlyBaseTexture(RxD3D9ResEntryHeader *resEntryHeader, RwUInt32 flags, RwBool lighting)
    instancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None
    lastTexture: "RwTexture" = None

    RWFUNCTION(RWSTRING("_rpLtMapD3D9RenderOnlyBaseTexture"))
    # 내부적으로 불리는 함수이다.. lock 호출 부분에서 이미 해줬음 2005.3.31 gemani

    instancedData = (resEntryHeader + 1)

    # force refresh
    lastTexture = (RwTexture *)0xffffffff

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes

    # Render
    while numMeshes -= 1:
        baseTexture = instancedData.material.texture

        # Set base texture
        if lastTexture != baseTexture:
            if baseTexture != None and (flags & (rxGEOMETRY_TEXTURED | rxGEOMETRY_TEXTURED2)) != 0:
                RwD3D9SetTexture(baseTexture, 0)

                if lastTexture == None or lastTexture == (RwTexture *)0xffffffff:
                    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

                    if (flags & rxGEOMETRY_MODULATE) != 0 and lighting == False:
                        RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
                        RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_CURRENT)
                        RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_TFACTOR)

                        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)
            else:
                RwD3D9SetTexture(None, 0)

                if (flags & rxGEOMETRY_MODULATE) != 0 and lighting == False:
                    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)

                    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
                    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
                else:
                    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

            lastTexture = baseTexture

        # Set blending params
        if instancedData.vertexAlpha or (0xFF != instancedData.material.color.alpha):
            _rwD3D9RenderStateVertexAlphaEnable(True)
        else:
            _rwD3D9RenderStateVertexAlphaEnable(False)

        # Set lighting material
        if lighting:
            RwD3D9SetSurfaceProperties(instancedData.material.surfaceProps, instancedData.material.color, flags)
        else:
            if flags & rxGEOMETRY_MODULATE:
                matcolor = &(instancedData.material.color)
                const D3DCOLOR color =
                ((((matcolor.alpha)<<24)|((matcolor.red)<<16)|((matcolor.green)<<8)|(matcolor.blue)))

                RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, color)

        RwD3D9SetVertexShader(instancedData.vertexShader)

        # Draw geometry
        if resEntryHeader.indexBuffer != None:
            # Draw the indexed primitive
            RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)
        else:
            RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

        # Move onto the next instancedData
        instancedData += 1

    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    RWRETURNVOID()

#
# _rpLtMapD3D9RenderOnlyLightmap

void: "static" = None
_rpLtMapD3D9RenderOnlyLightmap(RxD3D9ResEntryHeader *resEntryHeader, RwTexture *lightMap, RwUInt32 flags, RwBool lighting)
    instancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpLtMapD3D9RenderOnlyLightmap"))
    # 내부적으로 불리는 함수이다.. lock 호출 부분에서 이미 해줬음 2005.3.31 gemani

    # Set the lightmap
    RwD3D9SetTexture(lightMap, 0)

    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 1)

    if lighting or (flags & rxGEOMETRY_PRELIT) != 0:
        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_ADD)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

        if (flags & rxGEOMETRY_MODULATE) != 0 and lighting == False:
            RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_TFACTOR)

            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)
    else:
        if flags & rxGEOMETRY_MODULATE:
            RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)
        else:
            RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)

    # Get the instanced data
    instancedData = (resEntryHeader + 1)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes

    # Render
    while numMeshes -= 1:
        # Set blending params
        if instancedData.vertexAlpha or (0xFF != instancedData.material.color.alpha):
            _rwD3D9RenderStateVertexAlphaEnable(True)
        else:
            _rwD3D9RenderStateVertexAlphaEnable(False)

        # Set lighting material
        if lighting:
            RwD3D9SetSurfaceProperties(instancedData.material.surfaceProps, instancedData.material.color, flags)
        else:
            if flags & rxGEOMETRY_MODULATE:
                matcolor = &(instancedData.material.color)

                if *(matcolor) != 0xffffffff:
                    const D3DCOLOR color =
                    ((((matcolor.alpha)<<24)|((matcolor.red)<<16)|((matcolor.green)<<8)|(matcolor.blue)))

                    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, color)
                else:
                    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xffffffff)

        RwD3D9SetVertexShader(instancedData.vertexShader)

        # Draw geometry
        if resEntryHeader.indexBuffer != None:
            # Draw the indexed primitive
            RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)
        else:
            RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

        # Move onto the next instancedData
        instancedData += 1

    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)

    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    RWRETURNVOID()

#
# _rpLtMapD3D9RenderWithLightmap
void: "static" = None
_rpLtMapD3D9RenderWithLightmap(RxD3D9ResEntryHeader *resEntryHeader, RwTexture *lightMap, RwUInt32 flags)
    paletteLightmap: "RwBool" = None
    instancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpLtMapD3D9RenderWithLightmap"))
    # 내부적으로 불리는 함수이다.. lock 호출 부분에서 이미 해줬음 2005.3.31 gemani

    if RwRasterGetFormat(RwTextureGetRaster(lightMap)) & rwRASTERFORMATPAL8:
        paletteLightmap = True
    else:
        paletteLightmap = False

    # Get the instanced data
    instancedData = (resEntryHeader + 1)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes

    # Render
    RwD3D9SetTexture(lightMap, 1)

    if flags & rxGEOMETRY_MODULATE:
        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)
    else:
        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)

    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)

    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

    while numMeshes -= 1:
        baseTexture = instancedData.material.texture

        RwD3D9SetTexture(baseTexture, 0)

        if paletteLightmap and baseTexture and (RwRasterGetFormat(RwTextureGetRaster(baseTexture)) & rwRASTERFORMATPAL8) != 0 and baseTexture != lightMap:
            # #if defined(RWDEBUG)  (preprocessor? i barely know her)
            buff = [None] * 256  # was RwChar[256]

            rwsprintf(buff, "\n" "\tD3D9 is unable to use more than one palettized texture at a time.\n" "\tCheck textures '%s' and '%s'.", baseTexture.name, lightMap.name)

            RwDebugSendMessage(rwDEBUGMESSAGE, "LightMap plugin", buff)
            # #endif

            # Remove texture to convert
            RwD3D9SetTexture(None, 1)

            # Convert to non-palettized
            _rwD3D9RasterConvertToNonPalettized(RwTextureGetRaster(lightMap))

            paletteLightmap = False

            # Reset raster
            RwD3D9SetTexture(lightMap, 1)

        if flags & rxGEOMETRY_MODULATE:
            matcolor = &(instancedData.material.color)

            if *(matcolor) != 0xffffffff:
                const D3DCOLOR color =
                ((((matcolor.alpha)<<24)|((matcolor.red)<<16)|((matcolor.green)<<8)|(matcolor.blue)))

                RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, color)
            else:
                RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xffffffff)

        # Check material alpha
        if 0xFF != instancedData.material.color.alpha:
            _rwD3D9RenderStateVertexAlphaEnable(True)
        else:
            _rwD3D9RenderStateVertexAlphaEnable(False)

        RwD3D9SetVertexShader(instancedData.vertexShader)

        # Draw geometry
        if resEntryHeader.indexBuffer != None:
            # Draw the indexed primitive
            RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)
        else:
            RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

        # Move onto the next instancedData
        instancedData += 1

    RwD3D9SetTexture(None, 1)

    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    RWRETURNVOID()

#
# _rpLtMapD3D9RenderWithLightmapDualPass
void: "static" = None
_rpLtMapD3D9RenderWithLightmapDualPass(RxD3D9ResEntryHeader *resEntryHeader, RwTexture *lightMap, RwUInt32 flags)
    fogEnabled: "RwBool" = None
    fogColor: "RwUInt32" = None
    instancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None
    RwBlendFunction srcBlend, destBlend
    zWriteEnable: "RwBool" = None

    RWFUNCTION(RWSTRING("_rpLtMapD3D9RenderWithLightmapDualPass"))
    # 내부적으로 불리는 함수이다.. lock 호출 부분에서 이미 해줬음 2005.3.31 gemani

    RwD3D9GetRenderState(D3DRS_FOGENABLE, fogEnabled)

    if fogEnabled:
        RwD3D9GetRenderState(D3DRS_FOGCOLOR, fogColor)

    # Get the instanced data
    instancedData = (resEntryHeader + 1)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes

    while numMeshes -= 1:
        baseTexture = instancedData.material.texture
        matcolor = &(instancedData.material.color)

        RwD3D9SetVertexShader(instancedData.vertexShader)

        #
        # First Pass
        RwD3D9SetTexture(baseTexture, 0)

        if (flags & rxGEOMETRY_MODULATE) != 0 and *(matcolor) != 0xffffffff:
            const D3DCOLOR color =
            ((((matcolor.alpha)<<24)|((matcolor.red)<<16)|((matcolor.green)<<8)|(matcolor.blue)))

            RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, color)

            RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)
        else:
            RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
            RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
            RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)

        # Check material alpha
        if 0xFF != instancedData.material.color.alpha:
            _rwD3D9RenderStateVertexAlphaEnable(True)
        else:
            _rwD3D9RenderStateVertexAlphaEnable(False)

        # Draw geometry
        if resEntryHeader.indexBuffer != None:
            # Draw the indexed primitive
            RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)
        else:
            RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

        #
        # Second pass
        RwD3D9SetTexture(lightMap, 0)

        RwRenderStateGet(rwRENDERSTATESRCBLEND, (void *)&srcBlend)
        RwRenderStateGet(rwRENDERSTATEDESTBLEND, (void *)&destBlend)

        RwD3D9GetRenderState(D3DRS_ZWRITEENABLE, (void *)&zWriteEnable)
        RwD3D9SetRenderState(D3DRS_ZWRITEENABLE, False)

        _rwD3D9RenderStateVertexAlphaEnable(True)
        _rwD3D9RenderStateSrcBlend(rwBLENDZERO)
        _rwD3D9RenderStateDestBlend(rwBLENDSRCCOLOR)

        # If fog enabled, use white color to emulate the correct result
        if fogEnabled:
            RwD3D9SetRenderState(D3DRS_FOGCOLOR, 0xffffffff)

        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG1)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)

        RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 1)

        if resEntryHeader.indexBuffer != None:
            RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)
        else:
            RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

        RwD3D9SetRenderState(D3DRS_ZWRITEENABLE, zWriteEnable)

        _rwD3D9RenderStateSrcBlend(srcBlend)
        _rwD3D9RenderStateDestBlend(destBlend)

        if fogEnabled:
            RwD3D9SetRenderState(D3DRS_FOGCOLOR, fogColor)

        RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)

        # Move onto the next instancedData
        instancedData += 1

    RWRETURNVOID()

#
# _rpLtMapD3D9RenderWithLightmapVertexColor
void: "static" = None
_rpLtMapD3D9RenderWithLightmapVertexColor(RxD3D9ResEntryHeader *resEntryHeader, RwTexture *lightMap, RwUInt32 flags, RwBool lighting)
    paletteLightmap: "RwBool" = None
    instancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpLtMapD3D9RenderWithLightmapVertexColor"))
    # 내부적으로 불리는 함수이다.. lock 호출 부분에서 이미 해줬음 2005.3.31 gemani

    if RwRasterGetFormat(RwTextureGetRaster(lightMap)) & rwRASTERFORMATPAL8:
        paletteLightmap = True
    else:
        paletteLightmap = False

    RwD3D9SetTexture(lightMap, 0)

    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_ADD)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)

    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

    if (flags & rxGEOMETRY_MODULATE) != 0 and lighting == False:
        RwD3D9SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(2, D3DTSS_COLORARG1, D3DTA_TFACTOR)
        RwD3D9SetTextureStageState(2, D3DTSS_COLORARG2, D3DTA_CURRENT)

        RwD3D9SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(2, D3DTSS_ALPHAARG1, D3DTA_TFACTOR)
        RwD3D9SetTextureStageState(2, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
    else:
        RwD3D9SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_DISABLE)
        RwD3D9SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 1)
    RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 0)

    # Get the instanced data
    instancedData = (resEntryHeader + 1)

    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        baseTexture = instancedData.material.texture

        # Set vertex bleding modes (must be sone here)
        if instancedData.vertexAlpha or (0xFF != instancedData.material.color.alpha) or (baseTexture != None and _rwD3D9TextureHasAlpha(baseTexture)):
            _rwD3D9RenderStateVertexAlphaEnable(True)
        else:
            _rwD3D9RenderStateVertexAlphaEnable(False)

        # Set texture stages
        if paletteLightmap and baseTexture and (RwRasterGetFormat(RwTextureGetRaster(baseTexture)) & rwRASTERFORMATPAL8) != 0 and baseTexture != lightMap:
            # #if defined(RWDEBUG)
            buff = [None] * 256  # was RwChar[256]

            rwsprintf(buff, "\n" "\tD3D9 is unable to use more than one palettized texture at a time.\n" "\tCheck textures '%s' and '%s'.", baseTexture.name, lightMap.name)

            RwDebugSendMessage(rwDEBUGMESSAGE, "LightMap plugin", buff)
            # #endif

            # Remove texture to convert
            RwD3D9SetTexture(None, 0)

            # Convert to non-palettized
            _rwD3D9RasterConvertToNonPalettized(RwTextureGetRaster(lightMap))

            paletteLightmap = False

            # Reset raster
            RwD3D9SetTexture(lightMap, 0)

        RwD3D9SetTexture(baseTexture, 1)

        # Set light material
        if lighting:
            RwD3D9SetSurfaceProperties(instancedData.material.surfaceProps, instancedData.material.color, flags)
        else:
            if flags & rxGEOMETRY_MODULATE:
                matcolor = &(instancedData.material.color)
                if *(matcolor) != 0xffffffff:
                    const D3DCOLOR color =
                    ((((matcolor.alpha)<<24)|((matcolor.red)<<16)|((matcolor.green)<<8)|(matcolor.blue)))

                    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, color)
                else:
                    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xffffffff)

        RwD3D9SetVertexShader(instancedData.vertexShader)

        # Draw geometry
        if resEntryHeader.indexBuffer != None:
            # Draw the indexed primitive
            RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)
        else:
            RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

        # Move onto the next instancedData
        instancedData += 1

    RwD3D9SetTexture(None, 1)

    RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
    RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 1)

    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    RwD3D9SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_DISABLE)
    RwD3D9SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    RWRETURNVOID()

#
# _rpLtMapD3D9RenderWithLightmapVertexColorDualPass
void: "static" = None
_rpLtMapD3D9RenderWithLightmapVertexColorDualPass(RxD3D9ResEntryHeader *resEntryHeader, RwTexture *lightMap, RwUInt32 flags, RwBool lighting)
    fogEnabled: "RwBool" = None
    fogColor: "RwUInt32" = None
    instancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None
    RwBlendFunction srcBlend, destBlend
    zWriteEnable: "RwBool" = None

    RWFUNCTION(RWSTRING("_rpLtMapD3D9RenderWithLightmapVertexColorDualPass"))
    # 내부적으로 불리는 함수이다.. lock 호출 부분에서 이미 해줬음 2005.3.31 gemani

    RwD3D9GetRenderState(D3DRS_FOGENABLE, fogEnabled)

    if fogEnabled:
        RwD3D9GetRenderState(D3DRS_FOGCOLOR, fogColor)

    # Get the instanced data
    instancedData = (resEntryHeader + 1)

    # Render
    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        baseTexture = instancedData.material.texture

        RwD3D9SetVertexShader(instancedData.vertexShader)

        # Set vertex bleding modes (must be done here)
        if instancedData.vertexAlpha or (0xFF != instancedData.material.color.alpha):
            _rwD3D9RenderStateVertexAlphaEnable(True)
        else:
            _rwD3D9RenderStateVertexAlphaEnable(False)

        # Set light material
        if lighting:
            RwD3D9SetSurfaceProperties(instancedData.material.surfaceProps, instancedData.material.color, flags)
        else:
            if flags & rxGEOMETRY_MODULATE:
                matcolor = &(instancedData.material.color)
                if *(matcolor) != 0xffffffff:
                    const D3DCOLOR color =
                    ((((matcolor.alpha)<<24)|((matcolor.red)<<16)|((matcolor.green)<<8)|(matcolor.blue)))

                    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, color)
                else:
                    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xffffffff)

        #
        # First pass
        RwD3D9SetTexture(baseTexture, 0)

        if lighting:
            RwD3D9SetRenderState(D3DRS_LIGHTING, False)

        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)

        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

        if (flags & rxGEOMETRY_MODULATE) != 0 and lighting == False:
            RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TFACTOR)
            RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)

            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TFACTOR)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)
        else:
            RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
            RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

        # Draw geometry
        if resEntryHeader.indexBuffer != None:
            # Draw the indexed primitive
            RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)
        else:
            RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

        #
        # Second pass
        RwD3D9SetTexture(lightMap, 0)

        RwRenderStateGet(rwRENDERSTATESRCBLEND, (void *)&srcBlend)
        RwRenderStateGet(rwRENDERSTATEDESTBLEND, (void *)&destBlend)

        RwD3D9GetRenderState(D3DRS_ZWRITEENABLE, (void *)&zWriteEnable)
        RwD3D9SetRenderState(D3DRS_ZWRITEENABLE, False)

        if lighting:
            RwD3D9SetRenderState(D3DRS_LIGHTING, True)

        _rwD3D9RenderStateVertexAlphaEnable(True)
        _rwD3D9RenderStateSrcBlend(rwBLENDZERO)
        _rwD3D9RenderStateDestBlend(rwBLENDSRCCOLOR)

        # If fog enabled, use white color to emulate the correct result
        if fogEnabled:
            RwD3D9SetRenderState(D3DRS_FOGCOLOR, 0xffffffff)

        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_ADD)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

        RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 1)

        if resEntryHeader.indexBuffer != None:
            RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)
        else:
            RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

        if fogEnabled:
            RwD3D9SetRenderState(D3DRS_FOGCOLOR, fogColor)

        RwD3D9SetRenderState(D3DRS_ZWRITEENABLE, zWriteEnable)

        _rwD3D9RenderStateSrcBlend(srcBlend)
        _rwD3D9RenderStateDestBlend(destBlend)

        RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)

        # Move onto the next instancedData
        instancedData += 1

    RWRETURNVOID()

#
# _rpLtMapD3D9GetLightmap
static RwTexture *
_rpLtMapD3D9GetLightmap(void *object, RwUInt8 type)
    lightMap = None
    lightMapRaster = None

    RWFUNCTION(RWSTRING("_rpLtMapD3D9GetLightmap"))

    # Get the current object's lightmap
    if type == rpATOMIC:
        lightMap = RpLtMapAtomicGetLightMap(object)
    else:
        lightMap = RpLtMapWorldSectorGetLightMap(object)

    # Be sure that the lightmap don't use it's alpha channel
    lightMapRaster = RwTextureGetRaster(lightMap)
    _rwD3D9RasterRemoveAlphaFlag(lightMapRaster)

    RWRETURN(lightMap)

#
# _rpLtMapD3D9ValidateTextureDiffuseAdd
RwBool: "static" = None
_rpLtMapD3D9ValidateTextureDiffuseAdd(RxD3D9ResEntryHeader *resEntryHeader, RwTexture *lightMap, RwBool modulate)
    supported = True

    RWFUNCTION(RWSTRING("_rpLtMapD3D9ValidateTextureDiffuseAdd"))

    if VideoCardSupportsPixelShaders == False:
        instancedData: "RxD3D9InstanceData" = None
        numPasses: "RwUInt32" = None

        # Get the instanced data
        instancedData = (resEntryHeader + 1)

        RwD3D9SetTexture(lightMap, 0)
        RwD3D9SetTexture(instancedData.material.texture, 1)

        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_ADD)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

        RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_CURRENT)

        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

        if modulate:
            RwD3D9SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(2, D3DTSS_COLORARG1, D3DTA_TFACTOR)
            RwD3D9SetTextureStageState(2, D3DTSS_COLORARG2, D3DTA_CURRENT)

            RwD3D9SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
            RwD3D9SetTextureStageState(2, D3DTSS_ALPHAARG1, D3DTA_TFACTOR)
            RwD3D9SetTextureStageState(2, D3DTSS_ALPHAARG2, D3DTA_CURRENT)

        RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 1)

        RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 0)

        _rwD3D9RenderStateFlushCache()

        numPasses = 0
        if FAILED(IDirect3DDevice9_ValidateDevice(_RwD3DDevice, (DWORD *)&numPasses)) or numPasses != 1:
            supported = False

        RwD3D9SetTexture(None, 1)

        RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
        RwD3D9SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 1)

        RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

        RwD3D9SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_DISABLE)
        RwD3D9SetTextureStageState(2, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    RWRETURN(supported)

#
# _rpLtMapD3D9PipeCreate
void: "static" = None
_rpLtMapD3D9Callback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)
    lightMap: "RwTexture" = None
    resEntryHeader: "RxD3D9ResEntryHeader" = None
    lighting: "RwBool" = None

    RWFUNCTION(RWSTRING("_rpLtMapD3D9Callback"))

    # Get lightmap
    lightMap = _rpLtMapD3D9GetLightmap(object, type)

    # Set clipping
    _rwD3D9EnableClippingIfNeeded(object, type)

    # Default pixel shader
    RwD3D9SetPixelShader(None)

    # Get the instanced data
    resEntryHeader = (repEntry + 1)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Lock
    CS_RESENTRYHEADER_LOCK( resEntryHeader )
    #@} DDonSS

    #>@ 2005.3.31 gemani
    if not resEntryHeader.isLive:  #validation check
        #@{ 20050513 DDonSS : Threadsafe
        # ResEntry Unlock
        CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
        #@} DDonSS

        return
    #<@

    # Set Indices
    if resEntryHeader.indexBuffer != None:
        RwD3D9SetIndices(resEntryHeader.indexBuffer)

    # Set the stream source
    _rwD3D9SetStreams(resEntryHeader.vertexStream, resEntryHeader.useOffsets)

    # Set vertex declaration
    RwD3D9SetVertexDeclaration(resEntryHeader.vertexDeclaration)

    # Get lighting state
    RwD3D9GetRenderState(D3DRS_LIGHTING, lighting)

    # Choose render function
    if _rpLtMapGlobals.renderStyle & rpLTMAPSTYLERENDERLIGHTMAP:
        if _rpLtMapGlobals.renderStyle & rpLTMAPSTYLERENDERBASE:
            if lighting or (flags & rxGEOMETRY_PRELIT) != 0:
                # Some old cards force you to use the diffuse channel in the last stage
                if (flags & rxGEOMETRY_MODULATE) != 0 and lighting == False:
                    if NeedToValidateTextureDiffuseAddModulate:
                        VideoCardSupportsTextureDiffuseAddModulate =
                        _rpLtMapD3D9ValidateTextureDiffuseAdd(resEntryHeader, lightMap, True)

                        NeedToValidateTextureDiffuseAddModulate = False

                    if VideoCardSupportsTextureDiffuseAddModulate:
                        _rpLtMapD3D9RenderWithLightmapVertexColor(resEntryHeader, lightMap, flags, lighting)
                    else:
                        _rpLtMapD3D9RenderWithLightmapVertexColorDualPass(resEntryHeader, lightMap, flags, lighting)
                else:
                    if NeedToValidateTextureDiffuseAdd:
                        VideoCardSupportsTextureDiffuseAdd =
                        _rpLtMapD3D9ValidateTextureDiffuseAdd(resEntryHeader, lightMap, False)

                        NeedToValidateTextureDiffuseAdd = False

                    if VideoCardSupportsTextureDiffuseAdd:
                        _rpLtMapD3D9RenderWithLightmapVertexColor(resEntryHeader, lightMap, flags, lighting)
                    else:
                        _rpLtMapD3D9RenderWithLightmapVertexColorDualPass(resEntryHeader, lightMap, flags, lighting)
            else:
                if VideoCardMaxTextures > 1:
                    _rpLtMapD3D9RenderWithLightmap(resEntryHeader, lightMap, flags)
                else:
                    _rpLtMapD3D9RenderWithLightmapDualPass(resEntryHeader, lightMap, flags)
        else:
            _rpLtMapD3D9RenderOnlyLightmap(resEntryHeader, lightMap, flags, lighting)
    else:
        _rpLtMapD3D9RenderOnlyBaseTexture(resEntryHeader, flags, lighting)

    #@{ 20050513 DDonSS : Threadsafe
    # ResEntry Unlock
    CS_RESENTRYHEADER_UNLOCK( resEntryHeader )
    #@} DDonSS

    RWRETURNVOID()

#
# _rpLtMapD3D9PipeCreate
static RxPipeline *
_rpLtMapD3D9PipeCreate(RwInt32 type)
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpLtMapD3D9PipeCreate"))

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
                instanceNode = RxNodeDefinitionGetD3D9WorldSectorAllInOne()
            else:
                instanceNode = RxNodeDefinitionGetD3D9AtomicAllInOne()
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
                RxD3D9AllInOneSetRenderCallBack(node, _rpLtMapD3D9Callback)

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

    pipeline = _rpLtMapPipeline(D3D9ATOMICPIPE)

    RWRETURN(pipeline)

#
# _rpLtMapGetPlatformWorldSectorPipeline
RxPipeline *
_rpLtMapGetPlatformWorldSectorPipeline(void)
    pipeline: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpLtMapGetPlatformWorldSectorPipeline"))
    RWASSERT(0 < _rpLtMapGlobals.module.numInstances)

    pipeline = _rpLtMapPipeline(D3D9SECTORPIPE)

    RWRETURN(pipeline)

#
# _rpLtMapPlatformPipelinesDestroy
void
_rpLtMapPlatformPipelinesDestroy(void)
    RWFUNCTION(RWSTRING("_rpLtMapPlatformPipelinesDestroy"))

    if None != _rpLtMapPipeline(D3D9SECTORPIPE):
        RxPipelineDestroy(_rpLtMapPipeline(D3D9SECTORPIPE))
        _rpLtMapPipeline(D3D9SECTORPIPE) = None

    if None != _rpLtMapPipeline(D3D9ATOMICPIPE):
        RxPipelineDestroy(_rpLtMapPipeline(D3D9ATOMICPIPE))
        _rpLtMapPipeline(D3D9ATOMICPIPE) = None

    RWRETURNVOID()

#
# _rpLtMapPlatformPipelinesCreate
RwBool
_rpLtMapPlatformPipelinesCreate(void)
    d3dCaps: "D3DCAPS9" = None

    RWFUNCTION(RWSTRING("_rpLtMapPlatformPipelinesCreate"))

    RWASSERT(LTMAPMAXPIPES >= D3D9NUMPIPES)

    # D3D9 atomic lightmap pipeline
    _rpLtMapPipeline(D3D9ATOMICPIPE) = _rpLtMapD3D9PipeCreate(rpATOMIC)
    RWASSERT(None != _rpLtMapPipeline(D3D9ATOMICPIPE))

    # D3D9 sector lightmap pipeline.
    _rpLtMapPipeline(D3D9SECTORPIPE) = _rpLtMapD3D9PipeCreate(rwSECTORATOMIC)
    RWASSERT(None != _rpLtMapPipeline(D3D9SECTORPIPE))

    if (None == _rpLtMapPipeline(D3D9ATOMICPIPE)) or (None == _rpLtMapPipeline(D3D9SECTORPIPE)):
        _rpLtMapPlatformPipelinesDestroy()
        RWRETURN(False)

    #
    # Get some video card capabilities
    d3dCaps = RwD3D9GetCaps()
    VideoCardMaxTextures = d3dCaps.MaxSimultaneousTextures

    VideoCardSupportsPixelShaders = (((d3dCaps.PixelShaderVersion) & 0xffff) >= 0x0101)

    RWRETURN(True)
