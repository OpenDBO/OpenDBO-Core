# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgncpip/nodeImmRenderSetup.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtgncpip/nodeImmRenderSetup.c` (416 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Setting up packets to be scattered to an Im3D render pipeline
#
# Copyright (c) Criterion Software Limited

#
# *
# module : nodeImmRenderSetup.c                                            *
# *
# purpose: Sets up packets to be scattered to an Im3D render pipeline.     *
# Should run just after a RwIm3DRender[Indexed]Primitive() call.  *
# *

#
# includes

from rwcore import *  # noqa: F403 (it is fine)

from rpdbgerr import *  # noqa: F403 (it is fine)

from rtgncpip import *  # noqa: F403 (it is fine)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# ImmRenderSetupNode
#
# Sets up packets for an Im3D render pipeline. It inspects the current renderstate
# and sets each packet's renderstate on that basis. It also creates a scatter
# cluster and sends each packet to the appropriate rwIm3DRenderPipeline by copying
# that into the privatedata of the subsequent scatter node.
#
# It also creates a cluster for the indices (referenced atm, so rxCLFLAGS_EXTERNAL the cluster) and puts the appropriate primitive type in the meshstate.
#
# on entry: - (void *)Data is a pointer to an ImmRenderSetup struct
# on exit : -

RwBool: "static" = None
_ImmRenderSetupNode(RxPipelineNodeInstance * self, const RxPipelineNodeParam * params)
    stash: "_rwIm3DPoolStash" = None
    rsvp: "RxRenderStateVector" = None
    packet: "RxPacket" = None
    RxCluster *clObjVerts, *clCamVerts, *clDevVerts,
    *clMeshState, *clRenderState, *clIndices
    NumElements: "RwInt32" = None

    RWFUNCTION(RWSTRING("_ImmRenderSetupNode"))

    RWASSERT(None != self)

    stash = RxPipelineNodeParamGetData(params)
    RWASSERT(None != stash)

    if stash.objVerts == None:
        # okay, what's happened here is that the stash node has
        # not been executed.
        #
        # most likely reason for non-execution of the stash node
        # is that transform dispatched down its "all vertices rejected"
        # output
        #
        # we respond by effecting a soft terminate of the render pipe

        RWRETURN(True)

    # Get current renderstate into a renderstatevector here
    rsvp = RxRenderStateVectorCreate(True)
    RWASSERT(None != rsvp)

    packet = RxPacketCreate(self)
    RWASSERT(None != packet)

    clObjVerts = RxClusterLockWrite(packet, 0, self)
    if clObjVerts:
        # These are only used in a H/W T&L path so they're not
        # always gonna be present
        clObjVerts = RxClusterSetExternalData(clObjVerts, stash.objVerts, len(RxObjSpace3DVertex), stash.numVerts)
        RWASSERT(None != clObjVerts)

    # These don't get filled on HW T&L paths...
    if None != stash.camVerts:
        clCamVerts = RxClusterLockWrite(packet, 1, self)
        RWASSERT(None != clCamVerts)
        clCamVerts = RxClusterSetExternalData(clCamVerts, stash.camVerts, len(RxCamSpace3DVertex), stash.numVerts)
        RWASSERT(None != clCamVerts)

    # These don't get filled on HW T&L paths...
    if None != stash.devVerts:
        clDevVerts = RxClusterLockWrite(packet, 2, self)
        RWASSERT(None != clDevVerts)
        clDevVerts = RxClusterSetExternalData(clDevVerts, stash.devVerts, len(RxScrSpace2DVertex), stash.numVerts)
        RWASSERT(None != clDevVerts)

    RWASSERT(None != stash.meshState)
    clMeshState = RxClusterLockWrite(packet, 3, self)
    RWASSERT(None != clMeshState)

    # Set up the mesh data
    clMeshState = RxClusterSetExternalData(clMeshState, stash.meshState, len(RxMeshStateVector), 1)
    RWASSERT(None != clMeshState)

    RWASSERT(rwPRIMTYPENAPRIMTYPE != stash.primType)

    match stash.primType:
        case rwPRIMTYPETRISTRIP:
            NumElements = stash.numIndices - 2
        break
        case rwPRIMTYPETRILIST:
            NumElements = stash.numIndices / 3
        break
        case rwPRIMTYPEPOINTLIST:
            # We set it up for custom nodes to use but our later
            # nodes (inc. submit nodes) don't handle it
            NumElements = stash.numIndices
        break
        case rwPRIMTYPELINELIST:
            NumElements = stash.numIndices >> 1
        break
        case rwPRIMTYPEPOLYLINE:
            NumElements = stash.numIndices - 1
        break
        case rwPRIMTYPETRIFAN:
            NumElements = stash.numIndices - 2
        break
        case _:
            RWRETURN(False)
        break
    (stash.meshState).NumElements = NumElements
    (stash.meshState).PrimType = stash.primType

    # #ifdef RWMETRICS  (preprocessor? i barely know her)
    # We don't count lines/points
    if (rwPRIMTYPETRILIST == stash.primType) or (rwPRIMTYPETRIFAN == stash.primType) or (rwPRIMTYPETRISTRIP == stash.primType):
        RWSRCGLOBAL(metrics).numTriangles += NumElements
    # #endif /* RWMETRICS */

    clRenderState = RxClusterLockWrite(packet, 4, self)
    RWASSERT(None != clRenderState)

    if None != stash.renderState:
        flag = False

        clRenderState = RxClusterSetExternalData(clRenderState, stash.renderState, len(RxRenderStateVector), 1)
        RWASSERT(None != clRenderState)

        # sdm - so... we actually always use
        # current device renderstate, simply modifying to
        # reflect vertexalpha flag as at end transform pipe...?

        # Vertex Alpha enabling was setup in
        # nodeImmInstanceCSL - it can be turned off by the
        # current renderstate but not back on

        if (stash.renderState).Flags & rxRENDERSTATEFLAG_VERTEXALPHAENABLE:
            flag = True

        # Copy across the current renderstate
        *(stash.renderState) = *rsvp

        # nodeImmInstanceCSL says off off off!
        if flag == False:
            (stash.renderState).Flags &= ~rxRENDERSTATEFLAG_VERTEXALPHAENABLE
    else:
        clRenderState =
        RxClusterInitializeData(clRenderState, 1, len(RxRenderStateVector))
        RWASSERT(None != clRenderState)
        RWASSERT(None != RxClusterGetCursorData(clRenderState, RxRenderStateVector))
        *RxClusterGetCursorData(clRenderState, RxRenderStateVector) = *rsvp
        clRenderState.numUsed += 1

    RxRenderStateVectorDestroy(rsvp)

    if None != stash.indices:
        clIndices = RxClusterLockWrite(packet, 5, self)
        RWASSERT(None != clIndices)
        clIndices = RxClusterSetExternalData(clIndices, stash.indices, len(RxVertexIndex), stash.numIndices)
        RWASSERT(None != clIndices)

        RxPacketDispatch(packet, 0, self)
    else:
        # OooOOooh, an unindexed primitive!
        RxPacketDispatch(packet, 1, self)

    RWRETURN(True)

#
# \ingroup rtgencpipe
# \ref RxNodeDefinitionGetImmRenderSetup returns a pointer to a
# node to set up packets in an Im3D render pipeline.
#
# This node sets the primitive type of packet (in its mesh state
# cluster), adds indices to the packet (those passed in to the RwIm3D
# render function, if any), sets the render state cluster to that set
# up by the prior RwIm3D transform pipeline or to the current driver
# state if none was set previously.
#
# This is first node of the default generic Im3D render pipeline. It
# expects to receive a pointer to an _rwIm3DPoolStash struct through
# its (void *)data parameter. This contains the primitive type, rwIM3D
# flags, an (optional) \ref RwMatrix, the number of indices and vertices,
# pointers to indices, object-space vertices, optionally (not on
# platforms utilising hardware transformation) camera-space and
# screen-space vertices, an \ref RxMeshStateVector and optionally an
# \ref RxRenderStateVector.
#
# This node has two outputs. Packets with indices pass through the
# first output and packets without indices pass through the second
# output.
# The input requirements of this node:
#
# \verbatim
# RxClObjSpace3DVertices - don't want
# RxClCamSpace3DVertices - don't want
# RxClScrSpace2DVertices - don't want
# RxClMeshState          - don't want
# RxClRenderState        - don't want
# RxClIndices            - don't want
# \endverbatim
#
# The characteristics of this node's first output:
#
# \verbatim
# RxClObjSpace3DVertices - valid
# RxClCamSpace3DVertices - valid
# RxClScrSpace2DVertices - valid
# RxClMeshState          - valid
# RxClRenderState        - valid
# RxClIndices            - valid
# \endverbatim
#
# The characteristics of this node's second output:
#
# \verbatim
# RxClObjSpace3DVertices - valid
# RxClCamSpace3DVertices - valid
# RxClScrSpace2DVertices - valid
# RxClMeshState          - valid
# RxClRenderState        - valid
# RxClIndices            - invalid
# \endverbatim
#
# \return A pointer to a node to set up packets in an Im3D render pipeline.
#
# \see RxNodeDefinitionGetClipLine
# \see RxNodeDefinitionGetClipTriangle
# \see RxNodeDefinitionGetCullTriangle
# \see RxNodeDefinitionGetImmInstance
# \see RxNodeDefinitionGetImmMangleLineIndices
# \see RxNodeDefinitionGetImmMangleTriangleIndices
# \see RxNodeDefinitionGetScatter
# \see RxNodeDefinitionGetSubmitLine
# \see RxNodeDefinitionGetSubmitTriangle
# \see RxNodeDefinitionGetTransform
# \see RxNodeDefinitionGetUVInterp
#

RxNodeDefinition *
def RxNodeDefinitionGetImmRenderSetup():
    N1clofinterest = [ /* */
    # 0
    {&RxClObjSpace3DVertices, rxCLALLOWABSENT,
    rxCLRESERVED},
    # 1
    {&RxClCamSpace3DVertices, rxCLALLOWABSENT,
    rxCLRESERVED},
    # 2
    {&RxClScrSpace2DVertices, rxCLALLOWABSENT,
    rxCLRESERVED},
    # 3
    # 4
    # 5

NUMCLUSTERSOFINTEREST = True
((len(N1clofinterest))/(len(N1clofinterest[0])))

N1inputreqs = [ /* */
rxCLREQ_DONTWANT,
rxCLREQ_DONTWANT,
rxCLREQ_DONTWANT,
rxCLREQ_DONTWANT,
rxCLREQ_DONTWANT,
rxCLREQ_DONTWANT

N1outcl1 = [ /* */
# Note: if the objVerts cluster is not present (no subsequent
# node uses it) then it won't actually be valid, but since no
# other node uses it, it doesn't matter! Neat, huh? :)
rxCLVALID_VALID,
rxCLVALID_VALID,
rxCLVALID_VALID,
rxCLVALID_VALID,
rxCLVALID_VALID,
rxCLVALID_VALID

N1outcl2 = [ /* */
# Note: if the objVerts cluster is not present (no subsequent
# node uses it) then it won't actually be valid, but since no
# other node uses it, it doesn't matter! Neat, huh? :)
rxCLVALID_VALID,
rxCLVALID_VALID,
rxCLVALID_VALID,
rxCLVALID_VALID,
rxCLVALID_VALID,
rxCLVALID_INVALID

_ImmRenderSetupOut = RWSTRING("ImmRenderSetupOut")

static RwChar _ImmRenderSetupOutUnindexed[] =
def RWSTRING(arg0): ...

N1outputs = [ /* */
{_ImmRenderSetupOut,
N1outcl1,
rxCLVALID_INVALID},
{_ImmRenderSetupOutUnindexed,
N1outcl2,
rxCLVALID_INVALID}

NUMOUTPUTS = True
((len(N1outputs))/(len(N1outputs[0])))

static RwChar _ImmRenderSetup_csl[] =

def RWSTRING(csl): ...

nodeImmRenderSetupCSL = [  # initializer list, now a list
    _ImmRenderSetup_csl,
    [_ImmRenderSetupNode,
    None,
    None,
    None,
    None,
    None,
    None],
    [NUMCLUSTERSOFINTEREST,
    N1clofinterest,
    N1inputreqs,
    NUMOUTPUTS,
    N1outputs],
    0,
    False,
    0,
    ]

result = &nodeImmRenderSetupCSL

def RWAPIFUNCTION(RxNodeDefinitionGetImmRenderSetup): ...

# RWMESSAGE((RWSTRING("result %p"), result));

def RWRETURN(result): ...
