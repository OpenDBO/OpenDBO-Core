# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgncpip/nodeImmMangleTriangleIndices.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtgncpip/nodeImmMangleTriangleIndices.c` (444 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# nodeImmMangleTriangleIndices
#
# Conversion of indices into the format required for RwIm3D triangle render pipelines, on the basis of primitive type
#
# (c) Criterion Software Limited

#
# *
# module : nodeImmMangleTriangleIndices.c                                  *
# *
# purpose: Converts Indices into the format required for the current       *
# RwIm3D triangle render pipeline, on the basis of primitive type.*
# *

#
# includes

from rwcore import *  # noqa: F403 (it is fine)

from rpdbgerr import *  # noqa: F403 (it is fine)

from rtgncpip import *  # noqa: F403 (it is fine)

#
# local defines

MESSAGE = lambda _string: None
def RwDebugSendMessage(rwDEBUGMESSAGE, csl, _string):

    # #if (defined(RWDEBUG))  (preprocessor? i barely know her)
    RWCHECKSTRIDE = lambda RxTriangles: None
    MACRO_START \
{ \
if 0< (RxTriangles).stride:
    \
MESSAGE("Indices and RxTriangles stride mismatch - extra work done copying"); \
\
MACRO_STOP
# #endif /* (defined(RWDEBUG)) */

# #if (!defined(RWCHECKSTRIDE))
RWCHECKSTRIDE = lambda RxTriangles: /* No op */
# #endif /* (defined(RWCHECKSTRIDE)) */

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# ImmMangleTriangleIndicesNode
#
# Sets up indices for a given primitive type.
#
# At the moment, this merely expands tristrip/trifan/polyline indices and
# changes the primitive type to trilist or linelist, or generates indices
# if none are passed in.

RwBool: "static" = None
_ImmMangleTriangleIndicesNode(RxPipelineNodeInstance * self, const RxPipelineNodeParam * params)
    MeshState = None
    Indices = None
    numRxTriangles = 0
    packet: "RxPacket" = None
    MeshData: "RxMeshStateVector" = None
    indexData: "RwImVertexIndex" = None

    RWFUNCTION(RWSTRING("_ImmMangleTriangleIndicesNode"))

    packet = RxPacketFetch(self)
    RWASSERT(None != packet)

    MeshState = RxClusterLockWrite(packet, 0, self)
    RWASSERT(None != MeshState)
    MeshData = RxClusterGetCursorData(MeshState, RxMeshStateVector)
    RWASSERT(None != MeshData)

    # TODO: We don't want to copy Indices (they're external)
    # here, we want the resize below to do the copy!
    Indices = RxClusterLockRead(packet, 1)
    RWASSERT(None != Indices)

    # Expand indices to either
    # + trilists (for triangles) or
    # + linelists (for lines)
    # This behaviour should be superceded by specialised
    # pipelines/nodes which handle each primitive type properly
    if Indices.numUsed == 0:
        # We have to generate indices, this was an unindexed primitive
        RwUInt32 numIndices, i

        Indices = RxClusterLockWrite(packet, 1, self)
        RWASSERT(Indices != None)
        match MeshData.PrimType:
            case rwPRIMTYPETRILIST:
                RWASSERT(MeshData.NumElements > 0)
                numIndices = 3 * MeshData.NumElements
                Indices =
                RxClusterInitializeData(Indices, numIndices, len(RwImVertexIndex))
                RWASSERT(None != Indices)

                indexData =
                RxClusterGetCursorData(Indices, RwImVertexIndex)
                for i in range(0, numIndices):
                    *indexData = i
                    indexData += 1
                Indices.numUsed = numIndices

                break
            case rwPRIMTYPETRIFAN:
                # We need to expand to trilists
                RWASSERT(MeshData.NumElements > 0)
                numIndices = 3 * MeshData.NumElements
                Indices =
                RxClusterInitializeData(Indices, numIndices, len(RwImVertexIndex))
                RWASSERT(None != Indices)

                indexData =
                RxClusterGetCursorData(Indices, RwImVertexIndex)
                for i in range(0, MeshData.NumElements):
                    j = i + 1

                    *indexData = 0
                    indexData += 1
                    *indexData = j += 1
                    indexData += 1
                    *indexData = j
                    indexData += 1
                Indices.numUsed = numIndices

                MeshData.PrimType = rwPRIMTYPETRILIST

                break
            case rwPRIMTYPETRISTRIP:
                # We need to expand to trilists
                RWASSERT(MeshData.NumElements > 0)
                numIndices = 3 * MeshData.NumElements
                Indices =
                RxClusterInitializeData(Indices, numIndices, len(RwImVertexIndex))
                RWASSERT(None != Indices)

                indexData =
                RxClusterGetCursorData(Indices, RwImVertexIndex)
                for i in range(0, MeshData.NumElements):
                    *indexData = (i + (i & 1))
                    indexData += 1
                    *indexData = (i + ((i & 1) ^ 1))
                    indexData += 1
                    *indexData = (i + 2)
                    indexData += 1
                Indices.numUsed = numIndices

                MeshData.PrimType = rwPRIMTYPETRILIST

                break
            case _:
                MESSAGE("Input data was not of a recognised primitive type")
            RxPacketDispatch(packet, 0, self)
            RWRETURN(False)
            break
    else:
        match MeshData.PrimType:
            case rwPRIMTYPETRILIST:
                # Nothing to do but asserts, luvvly
                RWASSERT(Indices.numUsed >= 3)
                RWASSERT((Indices.numUsed % 3) == 0)
                RWASSERT(MeshData.NumElements = Indices.numUsed / 3)

                break
            case rwPRIMTYPETRIFAN:
                # We need to expand to trilists :o(
                i: "RwUInt32" = None
                RwImVertexIndex *newIndices, ind0, *oldInd, *newInd

                RWASSERT(Indices.numUsed >= 3)

                numRxTriangles = Indices.numUsed - 2
                RWASSERT(MeshData.NumElements = numRxTriangles)

                oldInd = RxClusterGetIndexedData(Indices, RwImVertexIndex, Indices.numUsed - 2)
                ind0 = *RxClusterGetCursorData(Indices, RwImVertexIndex)

                # Resize the indices cluster (avoiding copying
                # of the original, external index data).
                newIndices = (RwImVertexIndex *)
                RxHeapAlloc(RxPipelineNodeParamGetHeap(params), len(RwImVertexIndex) * numRxTriangles * 3)
                RWASSERT(None != newIndices)
                Indices = RxClusterSetData(Indices, newIndices, len(RwImVertexIndex), numRxTriangles * 3)
                RWASSERT(Indices != None)

                newInd =
                RxClusterGetIndexedData(Indices, RwImVertexIndex, (numRxTriangles - 1) * 3)

                # Now copy from end to beginning (supports copying in-place)
                for i in range(0, numRxTriangles):
                    newInd[2] = oldInd[1]
                    newInd[1] = oldInd[0]
                    newInd[0] = ind0

                    newInd -= 3
                    oldInd -= 1

                Indices.numUsed = numRxTriangles * 3

                MeshData.PrimType = rwPRIMTYPETRILIST

                break
            case rwPRIMTYPETRISTRIP:
                # We need to expand from trilists :o(
                RwUInt32 i, flip
                RwImVertexIndex *newIndices, ind0, ind1, *oldInd,

                *newInd

                RWASSERT(Indices.numUsed >= 3)

                numRxTriangles = Indices.numUsed - 2
                RWASSERT(MeshData.NumElements = numRxTriangles)

                oldInd = RxClusterGetIndexedData(Indices, RwImVertexIndex, Indices.numUsed - 3)

                # Resize the indices cluster (avoiding copying
                # of the original, external index data).
                newIndices = (RwImVertexIndex *)
                RxHeapAlloc(RxPipelineNodeParamGetHeap(params), len(RwImVertexIndex) * numRxTriangles * 3)
                RWASSERT(None != newIndices)
                Indices = RxClusterSetData(Indices, newIndices, len(RwImVertexIndex), numRxTriangles * 3)
                RWASSERT(Indices != None)

                newInd =
                RxClusterGetIndexedData(Indices, RwImVertexIndex, (numRxTriangles - 1) * 3)

                # Now copy from end to beginning (supports copying in-place)
                flip = (numRxTriangles & 1) ? (0x01) : (0x0)

                for i in range(0, numRxTriangles):
                    # Save the old value to prevent over writing as we approach the head
                    ind1 = oldInd[0 ^ flip]
                    ind0 = oldInd[1 ^ flip]

                    newInd[2] = oldInd[2]
                    newInd[1] = ind1
                    newInd[0] = ind0

                    newInd -= 3
                    oldInd -= 1

                    flip ^= 0x01

                Indices.numUsed = numRxTriangles * 3

                MeshData.PrimType = rwPRIMTYPETRILIST

                break
            case _:
                MESSAGE("Input data was not of a recognised primitive type")
            RxPacketDispatch(packet, 0, self)
            RWRETURN(False)
            break

    RxPacketDispatch(packet, 0, self)

    RWRETURN(True)

#
# \ingroup rtgencpipe
# \ref RxNodeDefinitionGetImmMangleTriangleIndices returns a pointer
# to a node to convert indices into the format required for RwIm3D triangle
# render pipelines, on the basis of primitive type.
#
# This node converts a cluster of RwImVertexIndexs into a cluster appropriate
# for the packet's primitive type. It currently expands indices for triangle
# strips and fans into triangle list indices and changes the primitive type
# to triangle list. It also generates indices if none are passed in. When
# there is a comprehensive set of nodes available to deal with unindexed
# geometry or geometry indexed in triangle strip or triangle fan order then
# this will be changed (clipping and culling triangle strips and fans is
# quite difficult, hence these nodes are not yet available).
#
# This node is the second node in the default generic RenderWare RwIm3D
# triangle render pipelines.
#
# The node has one output.
# The input requirements of this node:
#
# \verbatim
# RxClMeshState          - required
# RxClIndices            - optional
# \endverbatim
#
# The characteristics of this node's first output:
#
# \verbatim
# RxClMeshState          - valid
# RxClIndices            - valid
# \endverbatim
#
# \return A pointer to the node to convert the indices into the format
# required for triangles with the current pipeline, on the basis of the
# primitive type.
#
# \see RxNodeDefinitionGetClipLine
# \see RxNodeDefinitionGetClipTriangle
# \see RxNodeDefinitionGetCullTriangle
# \see RxNodeDefinitionGetImmInstance
# \see RxNodeDefinitionGetImmMangleLineIndices
# \see RxNodeDefinitionGetImmRenderSetup
# \see RxNodeDefinitionGetScatter
# \see RxNodeDefinitionGetSubmitLine
# \see RxNodeDefinitionGetSubmitTriangle
# \see RxNodeDefinitionGetTransform
# \see RxNodeDefinitionGetUVInterp
#

RxNodeDefinition *
def RxNodeDefinitionGetImmMangleTriangleIndices():

    N1clofinterest = [  # initializer list, now a list
        ,
        ,
        ]

    NUMCLUSTERSOFINTEREST = True
    ((len(N1clofinterest))/(len(N1clofinterest[0])))

    N1inputreqs = [  # initializer list, now a list
        rxCLREQ_REQUIRED,
        rxCLREQ_OPTIONAL,
        ]

    N1outValid = [  # initializer list, now a list
        rxCLVALID_VALID,
        rxCLVALID_VALID,
        ]

    # Need a new output to output lines (lines VALID triangles INVALID)
    # so we can use one node for tris and lines...

    _ImmRenderSetupOut = RWSTRING("ImmRenderSetupOut")

    N1outputs = [ /* */
    {_ImmRenderSetupOut,
    N1outValid,
    rxCLVALID_NOCHANGE}

NUMOUTPUTS = True
((len(N1outputs))/(len(N1outputs[0])))

static RwChar _NodeName[] =
def RWSTRING(csl): ...

static RxNodeDefinition NodeDefinition =
    _NodeName,
    {_ImmMangleTriangleIndicesNode,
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

result = &NodeDefinition

def RWAPIFUNCTION(RxNodeDefinitionGetImmMangleTriangleIndices): ...

# RWMESSAGE((RWSTRING("result %p"), result));

def RWRETURN(result): ...
