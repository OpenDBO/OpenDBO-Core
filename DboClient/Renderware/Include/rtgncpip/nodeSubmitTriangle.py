# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgncpip/nodeSubmitTriangle.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtgncpip/nodeSubmitTriangle.c` (330 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Submitting triangles to the rasteriser in custom pipelines
#
# Copyright (c) Criterion Software Limited

#
# *
# module : nodeSubmitTriangle.c                                            *
# *
# purpose: Submits triangles to the rasteriser                             *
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
def RwDebugSendMessage(rwDEBUGMESSAGE, arg1, _string):

    # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    #
    # functions
    #
    # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    #
    # SubmitTriangleNode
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
def SubmitTriangleNode(self, __RWUNUSED__):
    packet: "RxPacket" = None
    devVerts: "RxCluster" = None
    indices: "RxCluster" = None
    meshState: "RxCluster" = None
    renderState: "RxCluster" = None
    meshData = None
    rsvp: "RxRenderStateVector" = None

    RWFUNCTION(RWSTRING("SubmitTriangleNode"))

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

    # TODO: we assume TriLists here atm
    RWASSERT(meshData.NumVertices > 0)
    RWASSERT(meshData.NumElements > 0)
    RWASSERT(meshData.PrimType == rwPRIMTYPETRILIST)

    if (renderState != None) and (renderState.data != None):
        rsvp =
        RxClusterGetCursorData(renderState, RxRenderStateVector)
    else:
        rsvp = RXPIPELINEGLOBAL(defaultRenderState)

    # Set the appropriate texture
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

    # Set blending modes
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, (rxRENDERSTATEFLAG_VERTEXALPHAENABLE rsvp.Flags) ? True : False)

    # NOTE:
    # the test used for determining if triangles are not present is still
    # not definitive... we need to sort out clearly how you can tell if
    # clusters are alive/dead and what to do when the number of entries in
    # a cluster drops to zero (e.g here if all verts are clipped, and all
    # triangles culled)
    if (indices != None) and (indices.numAlloced > 0):
        vertices: "RwIm2DVertex" = None
        ind = RxClusterGetCursorData(indices, RxVertexIndex)
        RWASSERT(None != ind)
        RWASSERT(indices.stride == len(RxVertexIndex))

        vertices = RxClusterGetCursorData(devVerts, void)

        # Metrics updated inside here
        RwIm2DRenderIndexedPrimitive(rwPRIMTYPETRILIST, vertices, meshData.NumVertices, ind, indices.numUsed)
    else:
        # Make sure the number of vertices corresponds to a whole number of triangles!
        vertices: "RwIm2DVertex" = None
        numVertices = meshData.NumVertices

        RWASSERT((numVertices % 3) == 0)

        vertices = RxClusterGetCursorData(devVerts, void)

        # The vertices are in index order (we hope!!), so no need for indices
        # [metrics are updated inside here]
        RwIm2DRenderPrimitive(rwPRIMTYPETRILIST, vertices, numVertices)

    # Output the packet to the first (and only) output of this Node.
    # (something like multi-pass rendering could be done by subsequent Nodes)
    RxPacketDispatch(packet, 0, self)

    RWRETURN(True)

#
# \ingroup rtgencpipe
# \ref RxNodeDefinitionGetSubmitTriangle returns a pointer to a node
# to submit triangles to the rasteriser
#
# This node submits triangles to the rasteriser (it submits 2D triangles
# defined by RxScrSpace2DVertexes and RxTriangles, through the RwIm2D
# interface).
#
# The node as it is currently only supports submission of triangle lists
# (indexed or unindexed). Currently, triangle strips and fans are assumed
# to be expanded into triangle lists earlier in the pipeline (this occurs
# in the standard atomic and world sector instancing nodes and also in the
# Im3D node ImmMangleTriangleIndices.csl). Direct support for triangle strips
# (and possibly fans) will be added later. If the Triangles cluster is not
# present or contains no data then the vertices will be submitted as if they
# form an unindexed triangle list. This is the most efficient way to render
# a sequence of unconnected triangles - which, for example, is usually the
# case with particle systems.
#
# If the render state cluster is not present (or contains no data) then the
# node assumes that the packet's render state is the default render state,
# obtained through RxRenderStateVectorGetDefaultRenderStateVector(). This is
# used in this case to set render states prior to rasterisation.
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
# \return A pointer to a node to submit triangles to the rasteriser on success,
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
# \see RxNodeDefinitionGetSubmitLine
# \see RxNodeDefinitionGetTransform
# \see RxNodeDefinitionGetUVInterp
#

RxNodeDefinition *
def RxNodeDefinitionGetSubmitTriangle():
    N1clofinterest = [ /* */

NUMCLUSTERSOFINTEREST = True
((len(N1clofinterest))/(len(N1clofinterest[0])))

N1inputreqs = [ /* */
rxCLREQ_REQUIRED,
rxCLREQ_OPTIONAL,
rxCLREQ_REQUIRED,
rxCLREQ_OPTIONAL

N1outcl1 = [ /* */
rxCLVALID_VALID,
rxCLVALID_NOCHANGE,
rxCLVALID_VALID,
rxCLVALID_NOCHANGE

_SubmitOut = RWSTRING("SubmitOut")

N1outputs = [ /* */
{_SubmitOut,
N1outcl1,
rxCLVALID_NOCHANGE}

NUMOUTPUTS = True
((len(N1outputs))/(len(N1outputs[0])))

static RwChar _SubmitTriangle_csl[] =
def RWSTRING(csl): ...

nodeSubmitTriangleCSL = [  # initializer list, now a list
    _SubmitTriangle_csl,
    [SubmitTriangleNode,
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

result = &nodeSubmitTriangleCSL

def RWAPIFUNCTION(RxNodeDefinitionGetSubmitTriangle): ...

# #if (defined(RWSEATIDENTIFIER))  (preprocessor? i barely know her)
if True:  # scoped block (python does not have those, so here is an if)
    status: "RwBool" = None
    VolumeSerialNumber = 0
    RootPathName = None

    status = _rwSeatIdentifier(RootPathName, VolumeSerialNumber)
    RWMESSAGE(("VolumeSerialNumber %08lx status %ld", VolumeSerialNumber, status))
# #endif /* (defined(RWSEATIDENTIFIER)) */

def RWRETURN(result): ...
