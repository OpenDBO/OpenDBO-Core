# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d8/teamshadowd3d8.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d8/teamshadowd3d8.c` (778 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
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
from teamshadow import *  # noqa: F403 (it is fine)
from team import *  # noqa: F403 (it is fine)

from ......rpskin2.d3d8.skind3d8 import *  # noqa: F403 (it is fine)

from skindefs import *  # noqa: F403 (it is fine)

NUMCLUSTERSOFINTEREST = 0
NUMOUTPUTS = 0

#
#
#
# CUSTOM FAST SHADOWS D3D8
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

rpTeamD3D8ShadowLocalData = struct _rpTeamD3D8ShadowLocalData
@dataclass  # was a struct
class _rpTeamD3D8ShadowLocalData:
    self.shadeMode: "RwUInt32" = None
    self.zFunc: "RwUInt32" = None
    RwUInt32 srcBlend, dstBlend
    RwUInt32 alphaBlend, alphaTest
    self.fogColor: "RwUInt32" = None

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
rpTeamD3D8ShadowData: "rpTeamD3D8ShadowLocalData" = None

TeamShadowStaticPipelineIndex = TEAMPIPENULL
TeamShadowSkinedPipelineIndex = TEAMPIPENULL

# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

void: "static" = None
def TeamD3D8ShadowPipeOpen(fogEnabled):
    RWFUNCTION(RWSTRING("TeamD3D8ShadowPipeOpen"))

    # Remove any texture
    RwD3D8SetTexture(None, 0)

    #
    # set up texturing modes so shadows are black!
    RwD3D8GetRenderState( D3DRS_SHADEMODE, rpTeamD3D8ShadowData.shadeMode )
    RwD3D8SetRenderState( D3DRS_SHADEMODE, D3DSHADE_FLAT )

    # change zfunc to remove z artifacts
    RwD3D8GetRenderState( D3DRS_ZFUNC, rpTeamD3D8ShadowData.zFunc )
    RwD3D8SetRenderState( D3DRS_ZFUNC, D3DCMP_LESS )

    # setup blend mode for shadow
    RwD3D8GetRenderState( D3DRS_SRCBLEND, rpTeamD3D8ShadowData.srcBlend )
    RwD3D8GetRenderState( D3DRS_DESTBLEND, rpTeamD3D8ShadowData.dstBlend )

    RwD3D8SetRenderState( D3DRS_SRCBLEND, D3DBLEND_DESTCOLOR )
    RwD3D8SetRenderState( D3DRS_DESTBLEND, D3DBLEND_ZERO )

    # enable alpha blend
    RwD3D8GetRenderState( D3DRS_ALPHABLENDENABLE, rpTeamD3D8ShadowData.alphaBlend)
    RwD3D8SetRenderState( D3DRS_ALPHABLENDENABLE, True)

    # Disable alpha test
    RwD3D8GetRenderState( D3DRS_ALPHATESTENABLE, rpTeamD3D8ShadowData.alphaTest)
    RwD3D8SetRenderState( D3DRS_ALPHATESTENABLE, False)

    # Set correct fog color
    if fogEnabled:
        RwD3D8GetRenderState( D3DRS_FOGCOLOR, rpTeamD3D8ShadowData.fogColor)
        RwD3D8SetRenderState( D3DRS_FOGCOLOR, 0xffffffff)

    # Set lighting state
    RwD3D8SetRenderState(D3DRS_LIGHTING, False)

    RwD3D8SetRenderState(D3DRS_NORMALIZENORMALS, False)

    # Use only texture factor color
    RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
    RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

    RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_DISABLE)

    RwD3D8SetPixelShader(0)

    #
    # Use the stencil buffer so we don't render over top
    # of same shadow twice and make it too dark
    RwRenderStateSet( rwRENDERSTATESTENCILENABLE, True )
    RwRenderStateSet( rwRENDERSTATESTENCILPASS, rwSTENCILOPERATIONREPLACE )
    RwRenderStateSet( rwRENDERSTATESTENCILFUNCTION, rwSTENCILFUNCTIONNOTEQUAL )

    RwRenderStateSet( rwRENDERSTATESTENCILFUNCTIONREF, (void *)1 )

    RWRETURNVOID()

void: "static" = None
def TeamD3D8ShadowPipeClose(fogEnabled):
    RWFUNCTION(RWSTRING("TeamD3D8ShadowPipeClose"))

    RwRenderStateSet( rwRENDERSTATESTENCILENABLE, False )

    RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
    RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    if fogEnabled:
        RwD3D8SetRenderState( D3DRS_FOGCOLOR, rpTeamD3D8ShadowData.fogColor)

    RwD3D8SetRenderState( D3DRS_ALPHABLENDENABLE, rpTeamD3D8ShadowData.alphaBlend)
    RwD3D8SetRenderState( D3DRS_ALPHATESTENABLE, rpTeamD3D8ShadowData.alphaTest)

    RwD3D8SetRenderState( D3DRS_SHADEMODE, rpTeamD3D8ShadowData.shadeMode )

    RwD3D8SetRenderState( D3DRS_ZFUNC, rpTeamD3D8ShadowData.zFunc )

    RwD3D8SetRenderState( D3DRS_SRCBLEND, rpTeamD3D8ShadowData.srcBlend )
    RwD3D8SetRenderState( D3DRS_DESTBLEND, rpTeamD3D8ShadowData.dstBlend )

    RWRETURNVOID()

# ===========================================================================
# --- Shadows  --------------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Skinned Shadows  ------------------------------------------------------*
# ===========================================================================

#
# _rwTeamD3D8SkinnedShadowsRenderCallback
void
_rwTeamD3D8SkinnedShadowsRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)
    shadow: "RpTeamShadowRenderData" = None

    RWFUNCTION(RWSTRING("_rwTeamD3D8SkinnedShadowsRenderCallback"))

    shadow = _rpTeamShadowGetCurrentShadowData()

    if shadow.renderNumShadows > 0:
        fogEnabled: "RwBool" = None

        atomic: "RpAtomic" = None

        resEntryHeader: "RxD3D8ResEntryHeader" = None
        instancedData: "RxD3D8InstanceData" = None
        numMeshes: "RwInt32" = None

        ltmMtx: "RwMatrix" = None

        player: "RpTeamPlayer" = None
        RwMatrix shadowMtx, worldMatrix

        projPlaneNormal: "RwV3d" = None
        projPlaneD: "RwReal" = None
        i: "RwUInt32" = None
        shadowCol: "RwUInt32" = None

        RwV3d *shadowRight, *shadowUp, *shadowAt, *shadowPos

        shadowMtxTransposed: "_rpTeamD3D8MatrixTransposed" = None

        # Set shadows renderstates
        RwD3D8GetRenderState(D3DRS_FOGENABLE, fogEnabled)

        TeamD3D8ShadowPipeOpen(fogEnabled)

        #
        # Parallel projection matrix onto shadow plane (cos that's what the PS2 version does)
        # See Real Time Rendering for derivation of point source projection - parallel is similar.
        atomic = object
        RWASSERT(atomic)

        resEntryHeader = (repEntry + 1)

        ltmMtx = TeamFrameGetLTM(RpAtomicGetFrame(atomic))

        player = _rpTeamPlayerGetCurrentPlayer()

        shadowRight = RwMatrixGetRight(shadowMtx)
        shadowUp = RwMatrixGetUp(shadowMtx)
        shadowAt = RwMatrixGetAt(shadowMtx)
        shadowPos = RwMatrixGetPos(shadowMtx)

        projPlaneNormal = &(shadow.worldPlaneNormal.v3d.v)
        projPlaneD = RwV3dDotProduct(projPlaneNormal, &(shadow.worldPlanePos.v3d.v))

        shadowCol = 0xffffffff

        for i in range(0, shadow.renderNumShadows):
            projL = &(shadow.worldProjection[i].v3d.v)

            shadowRight.x = 1.0 - projPlaneNormal.x * projL.x
            shadowRight.y = - projPlaneNormal.x * projL.y
            shadowRight.z = - projPlaneNormal.x * projL.z
            shadowUp.x = - projPlaneNormal.y * projL.x
            shadowUp.y = 1.0 - projPlaneNormal.y * projL.y
            shadowUp.z = - projPlaneNormal.y * projL.z
            shadowAt.x = - projPlaneNormal.z * projL.x
            shadowAt.y = - projPlaneNormal.z * projL.y
            shadowAt.z = 1.0 - projPlaneNormal.z * projL.z
            shadowPos.x = projPlaneD * projL.x
            shadowPos.y = projPlaneD * projL.y
            shadowPos.z = projPlaneD * projL.z

            shadowMtx.flags = 0

            # Get the instanced data
            instancedData = (resEntryHeader + 1)

            #
            # Vertex shader
            if _rpTeamD3D8UsingVertexShader:
                if _rpTeamD3D8UsingLocalSpace:
                    RwMatrixMultiply(worldMatrix, ltmMtx, shadowMtx)

                    _rwTeamD3D8SkinMatrixMultiplyTranspose( shadowMtxTransposed, worldMatrix, _rpTeamD3D8projViewMatrix)
                else:
                    _rwTeamD3D8SkinMatrixMultiplyTranspose( shadowMtxTransposed, shadowMtx, _rpTeamD3D8projViewMatrix)

                RwD3D8SetVertexShaderConstant(VSCONST_REG_TRANSFORM_OFFSET, (const void *)&shadowMtxTransposed, VSCONST_REG_TRANSFORM_SIZE)

                if fogEnabled:
                    RwD3D8SetVertexShader(_rpTeamD3D8UnlitSkinVertexShader)
                else:
                    RwD3D8SetVertexShader(_rpTeamD3D8UnlitNoFogSkinVertexShader)
            else:
                RwMatrixMultiply(worldMatrix, ltmMtx, shadowMtx)

                RwD3D8SetTransformWorld(worldMatrix)

                RwD3D8SetVertexShader(instancedData.vertexShader)

            # Shadow col
            shadowCol = RwFastRealToUInt32( (((RwReal)1.0 - shadow.renderValues[i]) * (RwReal)255.0) )

            shadowCol = ( ((shadowCol) << 24) | ((shadowCol) << 16) | ((shadowCol) << 8) | shadowCol )

            RwD3D8SetRenderState(D3DRS_TEXTUREFACTOR, shadowCol)

            # Check clipping state
            RwD3D8SetRenderState(D3DRS_CLIPPING, (shadow.shadowClip & (1 << i)) != 0)

            #
            # Shadow region of each light needs unique ID in stencil buffer
            # this isn't quite right cause rpteam culls shadows in way that we can't
            # determine the original light, but it seems to work well enough...
            # RwRenderStateSet( rwRENDERSTATESTENCILFUNCTIONREF, (void *)(i+1) );

            # Get the number of meshes
            numMeshes = resEntryHeader.numMeshes
            while numMeshes -= 1:
                # Set the stream source
                RwD3D8SetStreamSource(0, instancedData.vertexBuffer, instancedData.stride)

                # Set the Index buffer
                RwD3D8SetIndices(instancedData.indexBuffer, instancedData.baseIndex)

                # Draw the indexed primitive
                RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)

                # Move onto the next instancedData
                instancedData += 1

        TeamD3D8ShadowPipeClose(fogEnabled)

    RWRETURNVOID()

#
# TeamShadowSkinD3D8AtomicAllInOnePipelineInit
RwBool: "static" = None
def TeamShadowSkinD3D8AtomicAllInOnePipelineInit(node):
    instanceData: "_rxD3D8SkinInstanceNodeData" = None

    RWFUNCTION(RWSTRING("TeamShadowSkinD3D8AtomicAllInOnePipelineInit"))

    instanceData = node.privateData

    instanceData.renderCallback = _rwTeamD3D8SkinnedShadowsRenderCallback

    instanceData.lightingCallback = None

    RWRETURN(True)

#
# NodeDefinitionGetD3D8TeamShadowSkinAtomicAllInOne returns a
# pointer to the \ref RxNodeDefinition associated with
# the Skin Atomic version of PowerPipe.
static RxNodeDefinition *
def NodeDefinitionGetD3D8TeamShadowSkinAtomicAllInOne():
    _TeamShadowSkinAtomicInstance_csl = "nodeTeamShadowSkinAtomicAllInOne.csl"

    nodeD3D8SkinAtomicAllInOneCSL = [ /* */
    _TeamShadowSkinAtomicInstance_csl, /* Name */
    { /* Nodemethods */
    _rxTeamD3D8SkinnedAtomicAllInOneNode, /* +nodebody -= 1 */
    None, /* +nodeinit -= 1 */
    None, /* +nodeterm -= 1 */
    TeamShadowSkinD3D8AtomicAllInOnePipelineInit, /* +pipelinenodeinit -= 1 */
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

def RWFUNCTION(NodeDefinitionGetD3D8TeamShadowSkinAtomicAllInOne): ...

def RWRETURN(nodeD3D8SkinAtomicAllInOneCSL): ...

static RxPipeline *
def TeamD3D8SkinnedShadowPipelineCreate():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("TeamD3D8SkinnedShadowPipelineCreate"))

    pipe = RxPipelineCreate()

    if pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_TEAMPLUGIN
        pipe.pluginData = TEAMD3D8PIPEID_SKINNED_SHADOW

        if (lpipe = RxPipelineLock(pipe)) != None:
            instanceNode: "RxNodeDefinition" = None

            #
            # Get the default instance node definition
            instanceNode = NodeDefinitionGetD3D8TeamShadowSkinAtomicAllInOne()
            RWASSERT(None != instanceNode)

            lpipe = RxLockedPipeAddFragment(lpipe, None, instanceNode, None)

            lpipe = RxLockedPipeUnlock(lpipe)

            RWASSERT(pipe == lpipe)
            RWRETURN(pipe)

        RxPipelineDestroy(pipe)

        pipe = None

    RWRETURN(pipe)

# ===========================================================================
# --- Static Shadows  -------------------------------------------------------*
# ===========================================================================

void
_rwTeamD3D8StaticShadowsRenderCallback(RwResEntry *repEntry, void *object, RwUInt8 type, RwUInt32 flags)
    shadow: "RpTeamShadowRenderData" = None

    RWFUNCTION(RWSTRING("_rwTeamD3D8StaticShadowsRenderCallback"))

    shadow = _rpTeamShadowGetCurrentShadowData()

    if shadow.renderNumShadows > 0:
        atomic: "RpAtomic" = None

        fogEnabled: "RwBool" = None

        resEntryHeader: "RxD3D8ResEntryHeader" = None
        instancedData: "RxD3D8InstanceData" = None
        numMeshes: "RwInt32" = None

        player: "RpTeamPlayer" = None

        i: "RwUInt32" = None
        shadowCol: "RwUInt32" = None

        ltmMtx: "RwMatrix" = None
        projPlaneNormal: "RwV3d" = None
        projPlaneD: "RwReal" = None
        RwMatrix shadowMtx, worldMatrix

        RwV3d *shadowRight, *shadowUp, *shadowAt, *shadowPos

        atomic = object
        RWASSERT(atomic)

        resEntryHeader = (repEntry + 1)

        shadowCol = 0xffffffff

        player = _rpTeamPlayerGetCurrentPlayer()

        # Set shadows renderstates
        RwD3D8GetRenderState(D3DRS_FOGENABLE, fogEnabled)

        TeamD3D8ShadowPipeOpen(fogEnabled)

        #
        # Parallel projection matrix onto shadow plane (cos that's what the PS2 version does)
        # See Real Time Rendering for derivation of point source projection - parallel is similar.

        ltmMtx = TeamFrameGetLTM(RpAtomicGetFrame(atomic))

        shadowRight = RwMatrixGetRight(shadowMtx)
        shadowUp = RwMatrixGetUp(shadowMtx)
        shadowAt = RwMatrixGetAt(shadowMtx)
        shadowPos = RwMatrixGetPos(shadowMtx)

        projPlaneNormal = &(shadow.worldPlaneNormal.v3d.v)

        projPlaneD = RwV3dDotProduct(projPlaneNormal, &(shadow.worldPlanePos.v3d.v))

        for i in range(0, shadow.renderNumShadows):
            projL = &(shadow.worldProjection[i].v3d.v)

            #
            # Calculate the transform matrix.
            shadowRight.x = 1.0 - projPlaneNormal.x * projL.x
            shadowRight.y = - projPlaneNormal.x * projL.y
            shadowRight.z = - projPlaneNormal.x * projL.z
            shadowUp.x = - projPlaneNormal.y * projL.x
            shadowUp.y = 1.0 - projPlaneNormal.y * projL.y
            shadowUp.z = - projPlaneNormal.y * projL.z
            shadowAt.x = - projPlaneNormal.z * projL.x
            shadowAt.y = - projPlaneNormal.z * projL.y
            shadowAt.z = 1.0 - projPlaneNormal.z * projL.z
            shadowPos.x = projPlaneD * projL.x
            shadowPos.y = projPlaneD * projL.y
            shadowPos.z = projPlaneD * projL.z

            RwMatrixUpdate(shadowMtx)

            RwMatrixMultiply(worldMatrix, ltmMtx, shadowMtx)

            RwD3D8SetTransformWorld(worldMatrix)

            shadowCol = RwFastRealToUInt32( (((RwReal)1.0 - shadow.renderValues[i]) * (RwReal)255.0) )

            shadowCol = ( ((shadowCol) << 24) | ((shadowCol) << 16) | ((shadowCol) << 8) | shadowCol )

            RwD3D8SetRenderState(D3DRS_TEXTUREFACTOR, shadowCol)

            # Check clipping state
            RwD3D8SetRenderState(D3DRS_CLIPPING, (shadow.shadowClip & (1 << i)) != 0)

            #
            # Shadow region of each light needs unique ID in stencil buffer
            # this isn't quite right cause rpteam culls shadows in way that we can't
            # determine the original light, but it seems to work well enough...
            # RwRenderStateSet( rwRENDERSTATESTENCILFUNCTIONREF, (void *)(i+1) );

            # Get the instanced data
            instancedData = (resEntryHeader + 1)

            #
            # Vertex shader
            RwD3D8SetVertexShader(instancedData.vertexShader)

            # Get the number of meshes
            numMeshes = resEntryHeader.numMeshes
            while numMeshes -= 1:
                # Set the stream source
                RwD3D8SetStreamSource(0, instancedData.vertexBuffer, instancedData.stride)

                # Set the Index buffer
                RwD3D8SetIndices(instancedData.indexBuffer, instancedData.baseIndex)

                # Draw the indexed primitive
                RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)

                # Move onto the next instancedData
                instancedData += 1

        TeamD3D8ShadowPipeClose(fogEnabled)

    RWRETURNVOID()

static RxPipeline *
def TeamD3D8StaticShadowPipelineCreate():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("TeamD3D8StaticShadowPipelineCreate"))

    pipe = RxPipelineCreate()

    if pipe:
        lpipe: "RxLockedPipe" = None
        plnode: "RxPipelineNode" = None

        pipe.pluginId = rwID_TEAMPLUGIN
        pipe.pluginData = TEAMD3D8PIPEID_STATIC_SHADOW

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
                plnode = RxPipelineFindNodeByName( lpipe, instanceNode.name, None, None )

                RxD3D8AllInOneSetRenderCallBack(plnode, _rwTeamD3D8StaticShadowsRenderCallback)

                RxD3D8AllInOneSetLightingCallBack(plnode, None)

                RWRETURN(pipe)

        RxPipelineDestroy(pipe)

        pipe = None

    RWRETURN(pipe)

# ---- CREATE PIPELINE -------------------------------------------------
RwBool
_rpTeamShadowPipelineCreate(void)
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpTeamShadowPipelineCreate"))

    pipe = TeamD3D8SkinnedShadowPipelineCreate()

    if pipe:
        TeamShadowSkinedPipelineIndex =
        _rpTeamPipeAddPipeDefinition(pipe, None, None)
        RWASSERT(TEAMPIPENULL != TeamShadowSkinedPipelineIndex)

        _rpTeamD3D8SetRenderPipeline(pipe, TEAMD3D8PIPEID_SKINNED_SHADOW)

    pipe = TeamD3D8StaticShadowPipelineCreate()

    if pipe:
        TeamShadowStaticPipelineIndex =
        _rpTeamPipeAddPipeDefinition(pipe, None, None)
        RWASSERT(TEAMPIPENULL != TeamShadowStaticPipelineIndex)

        _rpTeamD3D8SetRenderPipeline(pipe, TEAMD3D8PIPEID_STATIC_SHADOW)

    RWRETURN(True)

# ----------------------------------------------------------------------

# ---- DESTROY PIPELINE ------------------------------------------------
void
_rpTeamShadowPipelineDestroy(void)
    RWFUNCTION(RWSTRING("_rpTeamShadowPipelineDestroy"))

    RWASSERT(TEAMPIPENULL != TeamShadowSkinedPipelineIndex)
    _rpTeamPipeRemovePipeDefinition(TeamShadowSkinedPipelineIndex)

    RWASSERT(TEAMPIPENULL != TeamShadowStaticPipelineIndex)
    _rpTeamPipeRemovePipeDefinition(TeamShadowStaticPipelineIndex)

    TeamShadowStaticPipelineIndex = TEAMPIPENULL
    TeamShadowSkinedPipelineIndex = TEAMPIPENULL

    _rpTeamD3D8SetRenderPipeline(None, TEAMD3D8PIPEID_SKINNED_SHADOW)
    _rpTeamD3D8SetRenderPipeline(None, TEAMD3D8PIPEID_STATIC_SHADOW)

    RWRETURNVOID()
# ----------------------------------------------------------------------

# ----------------------------------------------------------------------
RxPipeline *
_rpTeamShadowGetPipeline(RpTeamElementType type, RwBool allInOne)
    pipeline: "RxPipeline" = None
    index: "TeamPipeIndex" = None

    RWFUNCTION(RWSTRING("_rpTeamShadowGetPipeline"))

    pipeline = None

    match type:
        case rpTEAMELEMENTSTATIC:
            index = TeamShadowStaticPipelineIndex
            break
        case rpTEAMELEMENTSKINNED:
            index = TeamShadowSkinedPipelineIndex
            break
        case _:
            RWASSERT(False)
            RWRETURN(None)

    pipeline = _rpTeamPipeGetPipeline(index)
    RWASSERT(None != pipeline)

    RWRETURN(pipeline)

# ----------------------------------------------------------------------

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
