# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d9/teamstaticd3d9.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d9/teamstaticd3d9.c` (570 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

import d3d9  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpteam import *  # noqa: F403 (it is fine)

from teampipes import *  # noqa: F403 (it is fine)
from teamstatic import *  # noqa: F403 (it is fine)
from team import *  # noqa: F403 (it is fine)

from teamshadowd3d9 import *  # noqa: F403 (it is fine)

#
#
#
# CUSTOM FAST SKIN
#
#

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

RENDERFLAGS_HAS_TEXTURE = 1
RENDERFLAGS_HAS_TFACTOR = 2

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
TeamStaticPipelineIndex = TEAMPIPENULL

# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

#
# _rpTeamD3D9RenderBlack
# Purpose:
# On entry:
# On exit :
void: "static" = None
_rpTeamD3D9RenderBlack(RxD3D9ResEntryHeader *resEntryHeader, RwBool hasTextureCoordinates)
    instancedData: "RxD3D9InstanceData" = None
    ditherEnable: "RwUInt32" = None
    shadeMode: "RwUInt32" = None
    useAlphaTexture: "RwBool" = None
    numMeshes: "RwInt32" = None
    baseTexture: "RwTexture" = None

    RWFUNCTION(RWSTRING("_rpTeamD3D9RenderBlack"))

    # Save some renderstates
    RwD3D9GetRenderState(D3DRS_DITHERENABLE, ditherEnable)
    RwD3D9GetRenderState(D3DRS_SHADEMODE, shadeMode)

    # No dither, No Gouraud, No vertex alpha
    _rwD3D9RenderStateVertexAlphaEnable(False)
    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, 0xff000000)
    RwD3D9SetRenderState(D3DRS_DITHERENABLE, False)
    RwD3D9SetRenderState(D3DRS_SHADEMODE, D3DSHADE_FLAT)

    # Always black color (only alpha channel may change)
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)

    RwD3D9SetTexture(None, 0)

    # force refresh
    useAlphaTexture = False

    # Get the instanced data
    instancedData = (resEntryHeader + 1)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        RWASSERT(instancedData.material != None)

        baseTexture = RpTeamMaterialGetPlayerTexture(instancedData.material, _rpTeamPlayerGetCurrentPlayer())

        # this function check internally for alpha channel
        if hasTextureCoordinates and baseTexture and _rwD3D9TextureHasAlpha(baseTexture):
            RwD3D9SetTexture(baseTexture, 0)

            if useAlphaTexture == False:
                useAlphaTexture = True

                # We only use the alpha channel from the texture
                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
        else:
            if useAlphaTexture:
                useAlphaTexture = False

                RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)

                RwD3D9SetTexture(None, 0)

        #
        # Vertex shader
        RwD3D9SetVertexShader(instancedData.vertexShader)

        #
        # Render
        if resEntryHeader.indexBuffer != None:
            RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)
        else:
            RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

        # Move onto the next instancedData
        instancedData += 1

    # Restore some renderstates
    RwD3D9SetRenderState(D3DRS_DITHERENABLE, ditherEnable)
    RwD3D9SetRenderState(D3DRS_SHADEMODE, shadeMode)

    RWRETURNVOID()

#
# _rpTeamD3D9StaticRenderCallback
# Purpose:
# On entry:
# On exit :
void: "static" = None
_rpTeamD3D9StaticRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)
    resEntryHeader: "RxD3D9ResEntryHeader" = None
    instancedData: "RxD3D9InstanceData" = None
    numMeshes: "RwInt32" = None
    lighting: "RwBool" = None
    vertexAlphaBlend: "RwBool" = None
    lastRenderFlags: "RwUInt32" = None
    baseTexture: "RwTexture" = None

    RWFUNCTION(RWSTRING("_rpTeamD3D9StaticRenderCallback"))

    #
    # Set the Default Pixel shader
    RwD3D9SetPixelShader(None)

    # Enable clipping
    if _rpTeamShadowGetCurrentShadowData()!=None:
        RwD3D9SetRenderState(D3DRS_CLIPPING, (_rpTeamShadowGetCurrentShadowData().playerClip & 0x2) != 0)
    else:
        atomic: "RpAtomic" = None
        cam: "RwCamera" = None
        boundingSphere: "RwSphere" = None

        atomic = object

        cam = RwCameraGetCurrentCamera()
        RWASSERT(cam)

        boundingSphere = RpAtomicGetWorldBoundingSphere(atomic)

        if RwD3D9CameraIsSphereFullyInsideFrustum(cam, boundingSphere):
            RwD3D9SetRenderState(D3DRS_CLIPPING, False)
        else:
            RwD3D9SetRenderState(D3DRS_CLIPPING, True)

    # Get header
    resEntryHeader = (repEntry + 1)

    #
    # Data shared between meshes
    if resEntryHeader.indexBuffer != None:
        RwD3D9SetIndices(resEntryHeader.indexBuffer)

    # Set the stream sources
    _rwD3D9SetStreams(resEntryHeader.vertexStream, resEntryHeader.useOffsets)

    #
    # Vertex Declaration
    RwD3D9SetVertexDeclaration(resEntryHeader.vertexDeclaration)

    # check lighting
    RwD3D9GetRenderState(D3DRS_LIGHTING, lighting)

    if lighting == False:
        if (flags & rxGEOMETRY_PRELIT) == 0:
            _rpTeamD3D9RenderBlack(resEntryHeader, (flags & (rxGEOMETRY_TEXTURED | rxGEOMETRY_TEXTURED2)) != 0)

            RWRETURNVOID()

    # Get vertex alpha Blend state
    vertexAlphaBlend = _rwD3D9RenderStateIsVertexAlphaEnable()

    # force refresh
    lastRenderFlags = 0x80000000

    # Get the instanced data
    instancedData = (resEntryHeader + 1)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        material: "RpMaterial" = None
        matcolor: "RwRGBA" = None
        currentRenderFlags = 0

        RWASSERT(instancedData.material != None)

        material = instancedData.material

        baseTexture = RpTeamMaterialGetPlayerTexture(material, _rpTeamPlayerGetCurrentPlayer())

        matcolor = *RpTeamMaterialGetPlayerColor(material, _rpTeamPlayerGetCurrentPlayer())

        if (0xFF != matcolor.alpha) or instancedData.vertexAlpha:
            if vertexAlphaBlend == False:
                vertexAlphaBlend = True

                _rwD3D9RenderStateVertexAlphaEnable(True)
        else:
            if vertexAlphaBlend != False:
                vertexAlphaBlend = False

                _rwD3D9RenderStateVertexAlphaEnable(False)

        if lighting:
            RwD3D9SetSurfaceProperties(&(material.surfaceProps), matcolor, flags)
        else:
            if flags & rxGEOMETRY_MODULATE:
                if *((const RwUInt32 *)&matcolor) != 0xffffffff:
                    tFactor: "RwUInt32" = None

                    currentRenderFlags |= RENDERFLAGS_HAS_TFACTOR

                    tFactor =
                    (((matcolor.alpha)<<24)|((matcolor.red)<<16)|((matcolor.green)<<8)|(matcolor.blue))

                    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, tFactor)

        if baseTexture != None and (flags & (rxGEOMETRY_TEXTURED | rxGEOMETRY_TEXTURED2)) != 0:
            currentRenderFlags |= RENDERFLAGS_HAS_TEXTURE

            RwD3D9SetTexture(baseTexture, 0)
        else:
            RwD3D9SetTexture(None, 0)

        if currentRenderFlags != lastRenderFlags:
            if currentRenderFlags & RENDERFLAGS_HAS_TEXTURE:
                if (lastRenderFlags & RENDERFLAGS_HAS_TEXTURE) == 0:
                    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

                if currentRenderFlags & RENDERFLAGS_HAS_TFACTOR:
                    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG1, D3DTA_CURRENT)
                    RwD3D9SetTextureStageState(1, D3DTSS_COLORARG2, D3DTA_TFACTOR)

                    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG1, D3DTA_CURRENT)
                    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)
                else:
                    if lastRenderFlags == (RENDERFLAGS_HAS_TEXTURE | RENDERFLAGS_HAS_TFACTOR):
                        RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
                        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)
            else:
                if currentRenderFlags & RENDERFLAGS_HAS_TFACTOR:
                    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_DIFFUSE)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_DIFFUSE)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)
                else:
                    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
                    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
                    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

                if lastRenderFlags == (RENDERFLAGS_HAS_TEXTURE | RENDERFLAGS_HAS_TFACTOR):
                    RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
                    RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

            lastRenderFlags = currentRenderFlags

        #
        # Vertex shader
        RwD3D9SetVertexShader(instancedData.vertexShader)

        #
        # Render
        if resEntryHeader.indexBuffer != None:
            RwD3D9DrawIndexedPrimitive(resEntryHeader.primType, instancedData.baseIndex, 0, instancedData.numVertices, instancedData.startIndex, instancedData.numPrimitives)
        else:
            RwD3D9DrawPrimitive(resEntryHeader.primType, instancedData.baseIndex, instancedData.numPrimitives)

        # Move onto the next instancedData
        instancedData += 1

    if lastRenderFlags == (RENDERFLAGS_HAS_TEXTURE | RENDERFLAGS_HAS_TFACTOR):
        RwD3D9SetTextureStageState(1, D3DTSS_COLOROP, D3DTOP_DISABLE)
        RwD3D9SetTextureStageState(1, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    RWRETURNVOID()

#
# TeamD3D9StaticPipelineCreate
static RxPipeline *
def TeamD3D9StaticPipelineCreate():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("TeamD3D9StaticPipelineCreate"))

    pipe = RxPipelineCreate()

    if pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_TEAMPLUGIN
        pipe.pluginData = TEAMD3D9PIPEID_STATIC

        if (lpipe = RxPipelineLock(pipe)) != None:
            instanceNode: "RxNodeDefinition" = None

            #
            # Get the default instance node definition
            instanceNode = RxNodeDefinitionGetD3D9AtomicAllInOne()
            RWASSERT(None != instanceNode)

            lpipe = RxLockedPipeAddFragment(lpipe, None, instanceNode, None)

            lpipe = RxLockedPipeUnlock(lpipe)

            RWASSERT(pipe == lpipe)

            if lpipe != None:
                plnode: "RxPipelineNode" = None

                plnode = RxPipelineFindNodeByName( lpipe, instanceNode.name, None, None )

                RxD3D9AllInOneSetLightingCallBack(plnode, _rxTeamD3D9AtomicLightingCallback)

                RxD3D9AllInOneSetRenderCallBack(plnode, _rpTeamD3D9StaticRenderCallback)

                RWRETURN(pipe)

        RxPipelineDestroy(pipe)

        pipe = None

    RWRETURN(pipe)

#
# _rpTeamStaticCustomPipelineCreate
RwBool
_rpTeamStaticCustomPipelineCreate(void)
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpTeamStaticCustomPipelineCreate"))

    pipe = TeamD3D9StaticPipelineCreate()

    if pipe:
        TeamStaticPipelineIndex = _rpTeamPipeAddPipeDefinition(pipe, None, None)

        _rpTeamD3D9SetRenderPipeline(pipe, TEAMD3D9PIPEID_STATIC)

        RWRETURN(True)

    RWRETURN(False)

void
_rpTeamStaticCustomPipelineDestroy(void)
    RWFUNCTION(RWSTRING("_rpTeamStaticCustomPipelineDestroy"))

    RWASSERT(TEAMPIPENULL != TeamStaticPipelineIndex)
    _rpTeamPipeRemovePipeDefinition(TeamStaticPipelineIndex)
    TeamStaticPipelineIndex = TEAMPIPENULL

    _rpTeamD3D9SetRenderPipeline(None, TEAMD3D9PIPEID_STATIC)

    RWRETURNVOID()

RxPipeline *
_rpTeamStaticGetCustomPipeline(void)
    RWFUNCTION(RWSTRING("_rpTeamStaticGetCustomPipeline"))
    RWRETURN(_rpTeamPipeGetPipeline(TeamStaticPipelineIndex))

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
