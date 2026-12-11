# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d8/teammatfxd3d8.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d8/teammatfxd3d8.c` (559 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Goku would have wanted this.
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
from teammatfx import *  # noqa: F403 (it is fine)
from team import *  # noqa: F403 (it is fine)

from ......rpmatfx.effectPipes import *  # noqa: F403 (it is fine)
from ......rpskin2.d3d8.skind3d8 import *  # noqa: F403 (it is fine)

from teamshadowd3d8 import *  # noqa: F403 (it is fine)
from teamskind3d8 import *  # noqa: F403 (it is fine)

#
#
#
# CUSTOM FAST MATFX D3D8
#
#

NUMCLUSTERSOFINTEREST = 0
NUMOUTPUTS = 0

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
TeamMatFXPipelineIndex = TEAMPIPENULL
TeamMatFXSkinnedPipelineIndex = TEAMPIPENULL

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
# TeamD3D8AtomicMatFXRenderCallback
void: "static" = None
def TeamD3D8AtomicMatFXRenderCallback(repEntry, object, type, flags):
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    effectType: "RpMatFXMaterialFlags" = None
    numMeshes: "RwInt32" = None
    lighting: "RwBool" = None
    forceBlack: "RwBool" = None

    matFXData: "rpMatFXMaterialData" = None
    bumpmap: "MatFXBumpMapData" = None
    envMapData: "MatFXEnvMapData" = None

    baseTexture: "RwTexture" = None
    oldColor: "RwRGBA" = None

    RWFUNCTION(RWSTRING("TeamD3D8AtomicMatFXRenderCallback"))

    if flags & rxGEOMETRY_PRELIT:
        # Emmisive color from the vertex colors
        RwD3D8SetRenderState(D3DRS_COLORVERTEX, True)
        RwD3D8SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_COLOR1)
    else:
        # Emmisive color from material, set to black in the submit node
        RwD3D8SetRenderState(D3DRS_COLORVERTEX, False)
        RwD3D8SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_MATERIAL)

    # Enable clipping
    if _rpTeamShadowGetCurrentShadowData()!=None:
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

    # Get the instanced data
    resEntryHeader = (repEntry + 1)
    instancedData = (resEntryHeader + 1)

    # Get lighting state
    RwD3D8GetRenderState(D3DRS_LIGHTING, lighting)

    if lighting or (flags & rxGEOMETRY_PRELIT) != 0 or (instancedData.vertexShader & D3DFVF_RESERVED0) != 0:
        forceBlack = False
    else:
        forceBlack = True

        RwD3D8SetTexture(None, 0)

        RwD3D8SetRenderState(D3DRS_TEXTUREFACTOR, 0xff000000)

        RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
        RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes
    while numMeshes -= 1:
        if not forceBlack:
            oldColor = instancedData.material.color

            instancedData.material.color =
            *RpTeamMaterialGetPlayerColor(instancedData.material,
            _rpTeamPlayerGetCurrentPlayer())

            if (instancedData.vertexShader & D3DFVF_RESERVED0) == 0:
                if lighting:
                    RwD3D8SetSurfaceProperties(instancedData.material.color, instancedData.material.surfaceProps, (flags & rxGEOMETRY_MODULATE))
            else:
                _rpTeamD3D8SetVertexShaderMaterialColor(instancedData.material)

            #
            # Render
            matFXData = *MATFXMATERIALGETDATA(instancedData.material)
            if None == matFXData:
                # This material hasn't been set up for MatFX so we
                # treat it as is it were set to rpMATFXEFFECTNULL
                effectType = rpMATFXEFFECTNULL
            else:
                effectType = matFXData.flags

            baseTexture = RpTeamMaterialGetPlayerTexture(instancedData.material, _rpTeamPlayerGetCurrentPlayer())

            match effectType:
                case rpMATFXEFFECTBUMPMAP:
                    bumpmap = MATFXD3D8BUMPMAPGETDATA(instancedData.material)

                    _rpMatFXD3D8AtomicMatFXBumpMapRender(instancedData, flags, baseTexture, bumpmap.texture, None)
                break

                case rpMATFXEFFECTENVMAP:
                    envMapData = MATFXD3D8ENVMAPGETDATA(instancedData.material, rpSECONDPASS)

                    _rpMatFXD3D8AtomicMatFXEnvRender(instancedData, flags, rpSECONDPASS, baseTexture, envMapData.texture)
                break

                case rpMATFXEFFECTBUMPENVMAP:
                    bumpmap = MATFXD3D8BUMPMAPGETDATA(instancedData.material)
                    envMapData = MATFXD3D8ENVMAPGETDATA(instancedData.material, rpTHIRDPASS)

                    _rpMatFXD3D8AtomicMatFXBumpMapRender(instancedData, flags, baseTexture, bumpmap.texture, envMapData.texture)
                break

                case rpMATFXEFFECTDUAL:
                    case rpMATFXEFFECTDUALUVTRANSFORM:
                        dualTexture = RpTeamMaterialGetPlayerDualTexture(instancedData.material, _rpTeamPlayerGetCurrentPlayer() )

                        _rpMatFXD3D8AtomicMatFXDualPassRender(instancedData, flags, baseTexture, dualTexture)
                break

                case rpMATFXEFFECTUVTRANSFORM:
                    case _:
                        _rpMatFXD3D8AtomicMatFXDefaultRender(instancedData, flags, baseTexture)
                break

            instancedData.material.color = oldColor
        else:
            _rpMatFXD3D8AtomicMatFXRenderBlack(instancedData)

        # Move onto the next instancedData
        instancedData += 1

    if forceBlack:
        RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
        RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    RWRETURNVOID()

#
# _rpTeamD3D8MatFXPipelineCreate
static RxPipeline *
def TeamD3D8MatFXPipelineCreate():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("TeamD3D8MatFXPipelineCreate"))

    pipe = RxPipelineCreate()

    if pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_TEAMPLUGIN
        pipe.pluginData = TEAMD3D8PIPEID_STATIC_MATFX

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

                RxD3D8AllInOneSetRenderCallBack(plnode, TeamD3D8AtomicMatFXRenderCallback)

                RxD3D8AllInOneSetLightingCallBack(plnode, _rxTeamD3D8AtomicLightingCallback)

                RWRETURN(pipe)

        RxPipelineDestroy(pipe)

        pipe = None

    RWRETURN(pipe)

# #if defined(TEAMSHADOWALLINONE)  (preprocessor? i barely know her)
#
# TeamD3D8AtomicMatFXSkinnedRenderCallback
void: "static" = None
def TeamD3D8AtomicMatFXSkinnedRenderCallback(repEntry, object, type, flags):
    RWFUNCTION(RWSTRING("TeamD3D8AtomicMatFXSkinnedRenderCallback"))

    if _rpTeamShadowGetCurrentShadowData().playerClip != 0:
        TeamD3D8AtomicMatFXRenderCallback(repEntry, object, type, flags)

    if not _rpTeamD3D8UsingVertexShader:
        _rwTeamD3D8SkinnedShadowsRenderCallback(repEntry, object, type, flags)

    RWRETURNVOID()
# #endif /*defined(TEAMSHADOWALLINONE)*/

#
# _rxTeamMatFXSkinD3D8AtomicAllInOnePipelineInit
RwBool: "static" = None
def TeamMatFXSkinD3D8AtomicAllInOnePipelineInit(node):
    instanceData: "_rxD3D8SkinInstanceNodeData" = None

    RWFUNCTION(RWSTRING("TeamMatFXSkinD3D8AtomicAllInOnePipelineInit"))

    instanceData = node.privateData

    # #if defined(TEAMSHADOWALLINONE)
    instanceData.renderCallback = TeamD3D8AtomicMatFXSkinnedRenderCallback
    # #else
    instanceData.renderCallback = TeamD3D8AtomicMatFXRenderCallback
    # #endif

    instanceData.lightingCallback = _rxTeamD3D8AtomicLightingCallback

    RWRETURN(True)

#
# _rxNodeDefinitionGetD3D8TeamMatFXSkinAtomicAllInOne returns a
# pointer to the \ref RxNodeDefinition associated with
# the Skin Atomic version of PowerPipe.
static RxNodeDefinition *
def NodeDefinitionGetD3D8TeamMatFXSkinAtomicAllInOne():
    _TeamMatFXSkinAtomicInstance_csl = "nodeTeamMatFXSkinAtomicAllInOne.csl"

    nodeD3D8MatFXSkinAtomicAllInOneCSL = [ /* */
    _TeamMatFXSkinAtomicInstance_csl, /* Name */
    { /* Nodemethods */
    _rxTeamD3D8SkinnedAtomicAllInOneNode, /* +nodebody -= 1 */
    None, /* +nodeinit -= 1 */
    None, /* +nodeterm -= 1 */
    TeamMatFXSkinD3D8AtomicAllInOnePipelineInit, /* +pipelinenodeinit -= 1 */
    None, /* +pipelineNodeTerm -= 1 */
    None, /* +pipelineNodeConfig -= 1 */
    None, /* +configMsgHandler -= 1 */
,
{ /* Io */
NUMCLUSTERSOFINTEREST, /* +NumClustersOfInterest -= 1 */
None, /* +ClustersOfInterest -= 1 */
None, /* +InputRequirements -= 1 */
NUMOUTPUTS, /* +NumOutputs -= 1 */
None /* +Outputs -= 1 */
,
len(_rxD3D8SkinInstanceNodeData),/* PipelineNodePrivateDataSize */
False, /* editable */
0 /* inPipes */

def RWFUNCTION(NodeDefinitionGetD3D8TeamMatFXSkinAtomicAllInOne): ...

def RWRETURN(nodeD3D8MatFXSkinAtomicAllInOneCSL): ...

static RxPipeline *
def TeamD3D8MatFXSkinnedPipelineCreate():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("TeamD3D8MatFXSkinnedPipelineCreate"))

    pipe = RxPipelineCreate()

    if pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_TEAMPLUGIN
        pipe.pluginData = TEAMD3D8PIPEID_SKINNED_MATFX

        if (lpipe = RxPipelineLock(pipe)) != None:
            instanceNode: "RxNodeDefinition" = None

            #
            # Get the default instance node definition
            instanceNode = NodeDefinitionGetD3D8TeamMatFXSkinAtomicAllInOne()
            RWASSERT(None != instanceNode)

            lpipe = RxLockedPipeAddFragment(lpipe, None, instanceNode, None)

            lpipe = RxLockedPipeUnlock(lpipe)

            RWASSERT(pipe == lpipe)
            RWRETURN(pipe)

        RxPipelineDestroy(pipe)

        pipe = None

    RWRETURN(pipe)

# ---------------------- CREATE PIPELINE -------------------------------
RwBool
_rpTeamMatFXPipelineCreate(void)
    RxPipeline *pipeStatic, *pipeSkinned

    RWFUNCTION(RWSTRING("_rpTeamMatFXPipelineCreate"))

    pipeStatic = TeamD3D8MatFXPipelineCreate()
    TeamMatFXPipelineIndex = _rpTeamPipeAddPipeDefinition(pipeStatic, None, None)

    pipeSkinned = TeamD3D8MatFXSkinnedPipelineCreate()
    TeamMatFXSkinnedPipelineIndex = _rpTeamPipeAddPipeDefinition(pipeSkinned, None, None)

    _rpTeamD3D8SetRenderPipeline(pipeStatic, TEAMD3D8PIPEID_STATIC_MATFX)
    _rpTeamD3D8SetRenderPipeline(pipeSkinned, TEAMD3D8PIPEID_SKINNED_MATFX)

    RWRETURN(True)

# ----------------------------------------------------------------------

# --------------------- DESTROY PIPELINE -------------------------------
void
_rpTeamMatFXPipelineDestroy(void)
    RWFUNCTION(RWSTRING("_rpTeamMatFXPipelineDestroy"))

    RWASSERT(TEAMPIPENULL != TeamMatFXSkinnedPipelineIndex)
    _rpTeamPipeRemovePipeDefinition(TeamMatFXSkinnedPipelineIndex)
    TeamMatFXSkinnedPipelineIndex = TEAMPIPENULL

    RWASSERT(TEAMPIPENULL != TeamMatFXPipelineIndex)
    _rpTeamPipeRemovePipeDefinition(TeamMatFXPipelineIndex)
    TeamMatFXPipelineIndex = TEAMPIPENULL

    _rpTeamD3D8SetRenderPipeline(None, TEAMD3D8PIPEID_STATIC_MATFX)
    _rpTeamD3D8SetRenderPipeline(None, TEAMD3D8PIPEID_SKINNED_MATFX)

    RWRETURNVOID()
# ----------------------------------------------------------------------

# ----------------------------------------------------------------------

RxPipeline *
_rpTeamMatFXGetPipeline(RpTeamElementType type, RwBool uv2)
    RWFUNCTION(RWSTRING("_rpTeamMatFXGetPipeline"))

    if type == rpTEAMELEMENTSKINNED:
        # custom skin pipe
        RWRETURN(_rpTeamPipeGetPipeline(TeamMatFXSkinnedPipelineIndex))
    elif type == rpTEAMELEMENTSTATIC:
        # just the usual matfx pipe
        RWRETURN(_rpTeamPipeGetPipeline(TeamMatFXPipelineIndex))

    RWRETURN(None)

# ----------------------------------------------------------------------

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
