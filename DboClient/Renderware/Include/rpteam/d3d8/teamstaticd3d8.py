# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d8/teamstaticd3d8.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d8/teamstaticd3d8.c` (417 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

import d3d8  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpteam import *  # noqa: F403 (it is fine)

from teampipes import *  # noqa: F403 (it is fine)
from teamstatic import *  # noqa: F403 (it is fine)
from team import *  # noqa: F403 (it is fine)

from teamshadowd3d8 import *  # noqa: F403 (it is fine)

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
# _rpTeamD3D8AtomicStaticRenderCallback
void: "static" = None
_rpTeamD3D8AtomicStaticRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    numMeshes: "RwInt32" = None
    lighting: "RwBool" = None
    vertexAlphaBlend: "RwBool" = None
    forceBlack: "RwBool" = None
    ditherEnable: "RwUInt32" = None
    shadeMode: "RwUInt32" = None
    lastVertexBuffer: "void" = None
    color: "RwRGBA" = None

    RWFUNCTION(RWSTRING("_rpTeamD3D8AtomicStaticRenderCallback"))

    # Get lighting state
    RwD3D8GetRenderState(D3DRS_LIGHTING, lighting)

    forceBlack = False

    if lighting:
        if flags & rxGEOMETRY_PRELIT:
            # Emmisive color from the vertex colors
            RwD3D8SetRenderState(D3DRS_COLORVERTEX, True)
            RwD3D8SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_COLOR1)
        else:
            # Emmisive color from material, set to black in the submit node
            RwD3D8SetRenderState(D3DRS_COLORVERTEX, False)
            RwD3D8SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_MATERIAL)
    else:
        if (flags & rxGEOMETRY_PRELIT) == 0:
            forceBlack = True

            RwD3D8GetRenderState(D3DRS_DITHERENABLE, ditherEnable)
            RwD3D8GetRenderState(D3DRS_SHADEMODE, shadeMode)

            RwD3D8SetRenderState(D3DRS_TEXTUREFACTOR, 0xff000000)
            RwD3D8SetRenderState(D3DRS_DITHERENABLE, False)
            RwD3D8SetRenderState(D3DRS_SHADEMODE, D3DSHADE_FLAT)

    # Enable clipping
    if _rpTeamShadowGetCurrentShadowData() != None:
        RwD3D8SetRenderState(D3DRS_CLIPPING, (_rpTeamShadowGetCurrentShadowData().playerClip & 0x2) != 0)
    else:
        atomic: "RpAtomic" = None
        cam: "RwCamera" = None
        boundingSphere: "RwSphere" = None

        atomic = object

        cam = RwCameraGetCurrentCamera()
        RWASSERT(cam)

        boundingSphere = RpAtomicGetWorldBoundingSphere(atomic)

        if RwD3D8CameraIsSphereFullyInsideFrustum(cam, boundingSphere):
            RwD3D8SetRenderState(D3DRS_CLIPPING, False)
        else:
            RwD3D8SetRenderState(D3DRS_CLIPPING, True)

    # Set texture to NULL if hasn't any texture flags
    if (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)) == 0:
        RwD3D8SetTexture(None, 0)

        if forceBlack:
            RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

            RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    # Get vertex alpha Blend state
    vertexAlphaBlend = _rwD3D8RenderStateIsVertexAlphaEnable()

    # Set Last vertex buffer to force the call
    lastVertexBuffer = (void *)0xffffffff

    # Get the instanced data
    resEntryHeader = (repEntry + 1)
    instancedData = (resEntryHeader + 1)

    #
    # Data shared between meshes

    #
    # Set the Default Pixel shader
    RwD3D8SetPixelShader(0)

    #
    # Vertex shader
    RwD3D8SetVertexShader(instancedData.vertexShader)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        RWASSERT(instancedData.material != None)

        color = *RpTeamMaterialGetPlayerColor(instancedData.material, _rpTeamPlayerGetCurrentPlayer())

        if (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)):
            baseTexture = RpTeamMaterialGetPlayerTexture(instancedData.material, _rpTeamPlayerGetCurrentPlayer())

            RwD3D8SetTexture(baseTexture, 0)

            if forceBlack:
                # Only change the colorop, we need to use the texture alpha channel
                RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
                RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

        if instancedData.vertexAlpha or (0xFF != color.alpha):
            if not vertexAlphaBlend:
                vertexAlphaBlend = True

                _rwD3D8RenderStateVertexAlphaEnable(True)
        else:
            if vertexAlphaBlend:
                vertexAlphaBlend = False

                _rwD3D8RenderStateVertexAlphaEnable(False)

        if lighting:
            if instancedData.vertexAlpha:
                RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_COLOR1)
            else:
                RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_MATERIAL)

            RwD3D8SetSurfaceProperties(color, instancedData.material.surfaceProps, (flags & rxGEOMETRY_MODULATE))

        #
        # Render

        # Set the stream source
        if lastVertexBuffer != instancedData.vertexBuffer:
            RwD3D8SetStreamSource(0, instancedData.vertexBuffer, instancedData.stride)

            lastVertexBuffer = instancedData.vertexBuffer

        # Set the Index buffer
        if instancedData.indexBuffer != None:
            RwD3D8SetIndices(instancedData.indexBuffer, instancedData.baseIndex)

            # Draw the indexed primitive
            RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)
        else:
            RwD3D8DrawPrimitive(instancedData.primType, instancedData.baseIndex, instancedData.numVertices)

        # Move onto the next instancedData
        instancedData += 1

    if forceBlack:
        RwD3D8SetRenderState(D3DRS_DITHERENABLE, ditherEnable)
        RwD3D8SetRenderState(D3DRS_SHADEMODE, shadeMode)

        if _rwD3D8RWGetRasterStage(0):
            RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TEXTURE)
            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)
        else:
            RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    RWRETURNVOID()

#
# TeamD3D8StaticPipelineCreate
static RxPipeline *
def TeamD3D8StaticPipelineCreate():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("TeamD3D8StaticPipelineCreate"))

    pipe = RxPipelineCreate()

    if pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_TEAMPLUGIN
        pipe.pluginData = TEAMD3D8PIPEID_STATIC

        if (lpipe = RxPipelineLock(pipe)) != None:
            instanceNode: "RxNodeDefinition" = None

            #
            # Get the default instance node definition
            instanceNode = RxNodeDefinitionGetD3D8AtomicAllInOne()
            RWASSERT(None != instanceNode)

            lpipe = RxLockedPipeAddFragment(lpipe, None, instanceNode, None)

            lpipe = RxLockedPipeUnlock(lpipe)

            RWASSERT(pipe == lpipe)

            if lpipe != None:
                plnode: "RxPipelineNode" = None

                plnode = RxPipelineFindNodeByName( lpipe, instanceNode.name, None, None )

                RxD3D8AllInOneSetLightingCallBack(plnode, _rxTeamD3D8AtomicLightingCallback)

                RxD3D8AllInOneSetRenderCallBack(plnode, _rpTeamD3D8AtomicStaticRenderCallback)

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

    pipe = TeamD3D8StaticPipelineCreate()

    if pipe:
        TeamStaticPipelineIndex = _rpTeamPipeAddPipeDefinition(pipe, None, None)

        _rpTeamD3D8SetRenderPipeline(pipe, TEAMD3D8PIPEID_STATIC)

        RWRETURN(True)

    RWRETURN(False)

void
_rpTeamStaticCustomPipelineDestroy(void)
    RWFUNCTION(RWSTRING("_rpTeamStaticCustomPipelineDestroy"))

    RWASSERT(TEAMPIPENULL != TeamStaticPipelineIndex)
    _rpTeamPipeRemovePipeDefinition(TeamStaticPipelineIndex)
    TeamStaticPipelineIndex = TEAMPIPENULL

    _rpTeamD3D8SetRenderPipeline(None, TEAMD3D8PIPEID_STATIC)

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
