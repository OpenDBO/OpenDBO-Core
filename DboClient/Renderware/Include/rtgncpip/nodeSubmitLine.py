# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgncpip/nodeSubmitLine.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtgncpip/nodeSubmitLine.c` (315 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Submitting lines to the rasteriser in custom pipelines
#
# Copyright (c) Criterion Software Limited
#
# *
# module : nodeSubmitLines.c                                               *
# *
# purpose: Submits lines to the rasteriser                                 *
# *

#
# includes

from rwcore import *  # noqa: F403 (it is fine)

import rpdbgerr  # surely this is on PyPI

from rtgncpip import *  # noqa: F403 (it is fine)


# TODO: get this to support submission of indexed/unindexed triangles
# of any primitive type (maybe leave out fans, tristrips are the important one) - so default trilists for atomics/worldsectors. Maybe have separate
# nodes for different primitive types, but the additional code in here
# would be very lightweight and reusing common code is best for maintenance

#
# local defines

MESSAGE = lambda _string: None
def RwDebugSendMessage(rwDEBUGMESSAGE, nodeSubmitLineCSL, _string):

    # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    #
    # functions
    #
    # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    #
    # SubmitLineNode
    #
    # TODO: we should be able to pass in an already-constructed set of indices to
    # this node, in a RxVertexIndex cluster - useful for multipass FX where indices
    # need only be generated once (and triangles backfaced once).
    # We require the indices cluster as CLREQOPTIONAL and test
    # (indices->flags & CLFLAGSVALID) to see if it had been previously generated.
    # If you want Submit to actually have different requirements depending on
    # position in the pipeline (ignore incoming indices (CLREQDONTCARE), Vs optionally take pre-generated indices (CLREQOPTIONAL)), you need two
    # NodeDefinitions (though they can refer to the same code): SubmitFirst &
    # SubmitSubsequent or some such.
    #
    # on entry: -
    # on exit : -

    RwBool: "static" = None
def SubmitLineNode(self, __RWUNUSED__):
    packet: "RxPacket" = None
    devVerts: "RxCluster" = None
    indices: "RxCluster" = None
    meshState: "RxCluster" = None
    renderState: "RxCluster" = None
    meshData: "RxMeshStateVector" = None
    rsvp: "RxRenderStateVector" = None
    ind: "RxVertexIndex" = None

    RWFUNCTION(RWSTRING("SubmitLineNode"))

    packet = RxPacketFetch(self)
    RWASSERT(None != packet)

    devVerts = RxClusterLockRead(packet, 0)
    indices = RxClusterLockRead(packet, 1)
    meshState = RxClusterLockRead(packet, 2)
    renderState = RxClusterLockRead(packet, 3)

    RWASSERT((devVerts != None) and (devVerts.data != None))
    RWASSERT( meshState != None)
    meshData = RxClusterGetCursorData(meshState, RxMeshStateVector)
    RWASSERT(meshData != None)

    # TODO: we assume LineLists here atm
    RWASSERT(meshData.NumVertices > 0)
    RWASSERT(meshData.NumElements > 0)
    RWASSERT(meshData.PrimType == rwPRIMTYPELINELIST)

    if (renderState != None) and (renderState.data != None):
        rsvp = RxClusterGetCursorData(renderState, RxRenderStateVector)
    else:
        rsvp = RXPIPELINEGLOBAL(defaultRenderState)

    if rsvp.TextureRaster:
        RwRenderStateSet(rwRENDERSTATETEXTURERASTER, rsvp.TextureRaster)
        RwRenderStateSet(rwRENDERSTATETEXTUREFILTER, rsvp.FilterMode)

        if rsvp.AddressModeU == rsvp.AddressModeV:
            RwRenderStateSet(rwRENDERSTATETEXTUREADDRESS, rsvp.AddressModeU)
        else:
            RwRenderStateSet(rwRENDERSTATETEXTUREADDRESSU, rsvp.AddressModeU)
            RwRenderStateSet(rwRENDERSTATETEXTUREADDRESSV, rsvp.AddressModeV)
    else:
        RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)

    # Set shading modes
    RwRenderStateSet(rwRENDERSTATESHADEMODE, rsvp.ShadeMode)

    # Set blending modes
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, (rxRENDERSTATEFLAG_VERTEXALPHAENABLE rsvp.Flags) ? True : False)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rsvp.SrcBlend)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rsvp.DestBlend)

    # Set ZBuffering modes
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, (rxRENDERSTATEFLAG_ZTESTENABLE rsvp.Flags) ? True : False)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, (rxRENDERSTATEFLAG_ZWRITEENABLE rsvp.Flags) ? True : False)

    if (None != indices) and (indices.numUsed > 0):
        vertices: "RwIm2DVertex" = None

        ind = RxClusterGetCursorData(indices, RxVertexIndex)
        RWASSERT(None != ind)
        RWASSERT(indices.stride == len(RxVertexIndex))

        vertices = (RxClusterGetCursorData(devVerts, void))
        RwIm2DRenderIndexedPrimitive(rwPRIMTYPELINELIST, vertices, meshData.NumVertices, ind, meshData.NumElements * 2)
    else:
        vertices: "RwIm2DVertex" = None
        vertices = (RxClusterGetCursorData(devVerts, void))
        RwIm2DRenderPrimitive(rwPRIMTYPELINELIST, vertices, meshData.NumVertices)

    # Output the packet to the first (and only) output of this Node.
    # (something like multi-pass rendering could be done by subsequent Nodes)
    RxPacketDispatch(packet, 0, self)

    RWRETURN(True)

#
# \ingroup rtgencpipe
# \ref RxNodeDefinitionGetSubmitLine returns a pointer to a node
# to submit lines to the rasterizer.
#
# This node submits lines to the rasterizer (it submits 2D lines
# defined by \ref RxScrSpace2DVertex'es and RxIndicess, through the
# RwIm2D interface).
#
# The node as it is currently only supports submission of line lists
# (indexed or unindexed). Currently, polylines are assumed to be
# expanded into line lists earlier in the pipeline (this occurs
# in the Im3D node ImmManglelineIndices.csl). Direct support for polylines
# will be added later.
#
# If the render state cluster is not present (or contains no data) then the
# node assumes that the packet's render state is the default render state,
# obtained through \ref RxRenderStateVectorGetDefaultRenderStateVector. This is
# used in this case to set render states prior to rasterization.
#
# The node has a single output and packets pass unchanged through this. The
# purpose of this is to allow packets to be modified and submitted again
# later on in the pipeline to perform multipass rendering.
#
# The node has a single output, through which packets pass unchanged.
# The input requirements of this node:
#
# \verbatim
# RxClScrSpace2DVertices - required
# RxClIndices            - optional
# RxClMeshState          - required
# RxClRenderState        - optional
# \endverbatim
#
# The characteristics of this node's first output:
#
# \verbatim
# RxClScrSpace2DVertices - no change
# RxClIndices            - no change
# RxClMeshState          - no change
# RxClRenderState        - no change
# \endverbatim
#
# \return A pointer to a node to submit lines to the rasterizer on success
# or NULL if there is an error
#
# \see RxNodeDefinitionGetClipLine
# \see RxNodeDefinitionGetClipTriangle
# \see RxNodeDefinitionGetCullTriangle
# \see RxNodeDefinitionGetImmInstance
# \see RxNodeDefinitionGetImmMangleLineIndices
# \see RxNodeDefinitionGetImmMangleTriangleIndices
# \see RxNodeDefinitionGetImmRenderSetup
# \see RxNodeDefinitionGetScatter
# \see RxNodeDefinitionGetSubmitTriangle
# \see RxNodeDefinitionGetTransform
# \see RxNodeDefinitionGetUVInterp
#

RxNodeDefinition *
def RxNodeDefinitionGetSubmitLine():

    N1clofinterest = [ /* */

NUMCLUSTERSOFINTEREST = True
((len(N1clofinterest))/(len(N1clofinterest[0])))

N1inputreqs = [ /* */
rxCLREQ_REQUIRED,
rxCLREQ_OPTIONAL,
rxCLREQ_REQUIRED,
rxCLREQ_OPTIONAL

N1outcl1 = [ /* */
rxCLVALID_NOCHANGE,
rxCLVALID_NOCHANGE,
rxCLVALID_NOCHANGE,
rxCLVALID_NOCHANGE

_SubmitOut = RWSTRING("SubmitOut")

N1outputs = [ /* */
{_SubmitOut,
N1outcl1,
rxCLVALID_NOCHANGE}

NUMOUTPUTS = True
((len(N1outputs))/(len(N1outputs[0])))

_SubmitLine_csl = RWSTRING("SubmitLine.csl")

static RxNodeDefinition nodeSubmitLineCSL =
    _SubmitLine_csl,
    {SubmitLineNode,
    None,
    None,
    None,
    None,
    None,
    None},
    {NUMCLUSTERSOFINTEREST,
    N1clofinterest,
    N1inputreqs,
    NUMOUTPUTS,
    N1outputs},
    0,
    False,
    0

result = &nodeSubmitLineCSL

def RWAPIFUNCTION(RxNodeDefinitionGetSubmitLine): ...

# RWMESSAGE((RWSTRING("result %p"), result));

def RWRETURN(result): ...
