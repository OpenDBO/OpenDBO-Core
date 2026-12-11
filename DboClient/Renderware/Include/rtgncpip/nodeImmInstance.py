# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgncpip/nodeImmInstance.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtgncpip/nodeImmInstance.c` (268 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Initialization of a packet with vertices passed in to RwIm3DTransform
#
# Copyright (c) Criterion Software Limited

#
# *
# module : nodeImmInstance.c                                               *
# *
# purpose: cache a transformed set of vertices for use by                  *
# RwIm3DRender[Indexed]Primitive()                                *
# *

#
# includes

from rwcore import *  # noqa: F403 (it is fine)

import rpdbgerr  # surely this is on PyPI

from rtgncpip import *  # noqa: F403 (it is fine)

#
# local defines

MESSAGE = lambda _string: None
def RwDebugSendMessage(rwDEBUGMESSAGE, csl, _string):

    #
    # ImmInstanceNode
    #
    # Take a set of RxObjSpace3DVertexes and put them in a packet with a rxCLFLAGS_EXTERNAL
    # RxObjSpace3DVertex cluster pointing at them. This will be
    # used by a subsequent transform node (which will produce CamVerts and DevVerts)
    # and the resulting packet(s) will be output to and cached by RwIm3DTranform()
    # (it's what called this pipeline, to execute up to and including the transform node and then stop) for use (or multiple uses) by calls to
    # RwIm3DRender[Indexed]Primitive().
    #
    # on entry: Self   - the pipelineNodeInstance referencing this code.
    # Used to get all info about cluster arrangements.
    # Memory - the MemoryArena from which this Node should get any memory
    # it needs
    # Data   - the ImmPool which holds the verts to be transformed
    # on exit : TRUE on success, FALSE on failure

    RwBool: "static" = None
def ImmInstanceNode(self, params):
    pool: "rwIm3DPool" = None
    vertices: "RxObjSpace3DVertex" = None
    packet: "RxPacket" = None

    OpaqueWhite = [ 255, 255, 255, 255 ]
    NumVerts: "RwUInt32" = None

    RxCluster *ObjVerts, *MeshState, *RenderState
    MeshData: "RxMeshStateVector" = None
    rsvp: "RxRenderStateVector" = None

    RWFUNCTION(RWSTRING("ImmInstanceNode"))

    pool = RxPipelineNodeParamGetData(params)
    RWASSERT(None != pool)

    vertices = pool.elements
    RWASSERT(None != vertices)
    NumVerts = pool.numElements

    packet = RxPacketCreate(self)

    RWASSERT(None != packet)

    ObjVerts = RxClusterLockWrite(packet, 0, self)
    MeshState = RxClusterLockWrite(packet, 1, self)
    RenderState = RxClusterLockWrite(packet, 2, self)

    # Create space in clusters
    MeshState = RxClusterInitializeData(MeshState, 1, len(RxMeshStateVector))
    RWASSERT(None != MeshState)
    RenderState = RxClusterInitializeData(RenderState, 1, len(RxRenderStateVector))
    RWASSERT(None != RenderState)

    # Set up the ObjVerts cluster, which references external data
    RxClusterSetExternalData(ObjVerts, pool.elements, pool.stride, NumVerts)

    # Set up MeshState data for this packet
    MeshData = RxClusterGetCursorData(MeshState, RxMeshStateVector)

    MeshData.Flags = rxGEOMETRY_COLORED
    # TODO: Crop vertices (set stride here to offsetof(RxObjSpace3DVertex, u)) if no RxUVs?
    MeshData.Flags |=
    (pool.stash.flags & rwIM3D_VERTEXUV) ? (rxGEOMETRY_TEXTURED) : (0)
    MeshData.SourceObject = pool
    # Set up the Local to Camera matrix for this Im3D vertex pool
    if pool.stash.ltm:
        RwMatrixCopy(MeshData.Obj2Cam, pool.stash.ltm)
        # Following set up during RwCameraBeginUpdate
        RwMatrixTransform(MeshData.Obj2Cam, &((RWSRCGLOBAL (curCamera)).viewMatrix), rwCOMBINEPOSTCONCAT)
        RwMatrixCopy(MeshData.Obj2World, pool.stash.ltm)
    else:
        RwMatrixCopy(MeshData.Obj2Cam, &((RWSRCGLOBAL(curCamera)).viewMatrix))
        RwMatrixSetIdentity(MeshData.Obj2World)
    MeshData.SurfaceProperties.ambient = ((RwReal)1)
    MeshData.SurfaceProperties.diffuse = ((RwReal)1)
    MeshData.SurfaceProperties.specular = ((RwReal)1)
    MeshData.Texture = None
    MeshData.MatCol = OpaqueWhite
    MeshData.Pipeline = None; /* the im3DRenderPipeline is specified later */
    MeshData.PrimType = rwPRIMTYPENAPRIMTYPE
    /* Not defined till the RenderPipeline */
    MeshData.NumElements = 0
    MeshData.NumVertices = NumVerts
    MeshData.ClipFlagsAnd = 0
    MeshData.ClipFlagsOr = 0

    # #ifdef RWMETRICS  (preprocessor? i barely know her)
    RWSRCGLOBAL(metrics).numVertices += NumVerts
    # #endif /* RWMETRICS */

    MeshState.numUsed += 1

    # Set up RenderState data for this packet
    rsvp = RxClusterGetCursorData(RenderState, RxRenderStateVector)
    *rsvp = RXPIPELINEGLOBAL(defaultRenderState)
    rsvp.Flags |=
    (pool.stash.flags & rwIM3D_ALLOPAQUE) ? (0)
    super().__init__()  # was a C++ initializer list: (rxRENDERSTATEFLAG_VERTEXALPHAENABLE)
    RenderState.numUsed += 1

    # Ready for next mesh
    RxPacketDispatch(packet, 0, self)

    RWRETURN(True)

#
# \ingroup rtgencpipe
# \ref RxNodeDefinitionGetImmInstance returns a pointer to a node
# to initialize a packet with vertices passed in to RwIm3DTransform
#
# This node creates and initializes a packet such that its
# RxObjSpace3DVertex cluster points to the vertices passed in to
# RwIm3DTransform. It also sets up an appropriate mesh state cluster.
#
# The object-space vertices are obtained through the (void *)data pointer
# of the node. RwIm3DTransform passes in a pointer to a rwIm3DPool struct
# through this parameter. This struct contains the number of elements
# (vertices), a pointer to the vertex array, the stride of said array,
# the object-to-world transformation matrix of the vertices (if they have
# one) and flags determining whether UV values need be present in the
# vertices.
#
# The node has one output, through which initialized packets pass
# The input requirements of this node:
#
# \verbatim
# RxClObjSpace3DVertices - don't want
# RxClMeshState          - don't want
# RxClRenderState        - don't want
# \endverbatim
#
# The characteristics of this node's first output:
#
# \verbatim
# RxClObjSpace3DVertices - valid
# RxClMeshState          - valid
# RxClRenderState        - valid
# \endverbatim
#
# \return A pointer to the node to initialize a packet with vertices passed in
# to RwIm3DTransform on success, or NULL if there is an error
#
# \see RxNodeDefinitionGetClipLine
# \see RxNodeDefinitionGetClipTriangle
# \see RxNodeDefinitionGetCullTriangle
# \see RxNodeDefinitionGetImmMangleLineIndices
# \see RxNodeDefinitionGetImmMangleTriangleIndices
# \see RxNodeDefinitionGetImmRenderSetup
# \see RxNodeDefinitionGetScatter
# \see RxNodeDefinitionGetSubmitLine
# \see RxNodeDefinitionGetSubmitTriangle
# \see RxNodeDefinitionGetTransform
# \see RxNodeDefinitionGetUVInterp
#

RxNodeDefinition *
def RxNodeDefinitionGetImmInstance():
    N1clofinterest = [ /* */

NUMCLUSTERSOFINTEREST = True
((len(N1clofinterest))/(len(N1clofinterest[0])))

N1inputreqs = [ /* */
rxCLREQ_DONTWANT,
rxCLREQ_DONTWANT,
rxCLREQ_DONTWANT

N1outcl1 = [ /* */
rxCLVALID_VALID,
rxCLVALID_VALID,
rxCLVALID_VALID

_ImmInstanceOut = RWSTRING("ImmInstanceOut")

N1outputs = [ /* */
{_ImmInstanceOut,
N1outcl1,
rxCLVALID_NOCHANGE}

NUMOUTPUTS = True
((len(N1outputs))/(len(N1outputs[0])))

_ImmInstance_csl = RWSTRING("ImmInstance.csl")

nodeImmInstanceCSL = [  # initializer list, now a list
    _ImmInstance_csl,
    [ImmInstanceNode,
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

result = &nodeImmInstanceCSL

def RWAPIFUNCTION(RxNodeDefinitionGetImmInstance): ...

# RWMESSAGE((RWSTRING("result %p"), result));

def RWRETURN(result): ...
