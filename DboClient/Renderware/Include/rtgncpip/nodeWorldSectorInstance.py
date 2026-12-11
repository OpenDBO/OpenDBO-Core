# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgncpip/nodeWorldSectorInstance.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtgncpip/nodeWorldSectorInstance.c` (734 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# nodeWorldSectorInstance
# Instancing a world sector |
#
# Copyright (c) Criterion Software Limited

#
# *
# module : nodeWorldSectorInstance.c                                       *
# *
# purpose: yawn...                                                         *
# *

#
# includes

import rwcore  # surely this is on PyPI
import rpdbgerr  # surely this is on PyPI
from rpworld import *  # noqa: F403 (it is fine)
from p2stdclsw import *  # noqa: F403 (it is fine)

import math  # surely this is on PyPI

# Pick up prototype for memset
import string  # surely this is on PyPI
# #if (defined(_MSC_VER))  (preprocessor? i barely know her)
# #if (_MSC_VER>=1000)
import memory  # surely this is on PyPI
# #endif /* (_MSC_VER>=1000) */
# #endif /* (defined(_MSC_VER)) */

from rtgncpip import *  # noqa: F403 (it is fine)

#
# local types

InstancedMesh = struct InstancedMesh
@dataclass  # was a struct
class InstancedMesh:
    self.indices: "RxVertexIndex" = None
    self.numIndices: "RwUInt32" = None
    self.vertices: "RxObjSpace3DVertex" = None
    self.numVerts: "RwUInt32" = None
    self.sizeOfVert: "RwUInt32" = None
    self.material: "RpMaterial" = None
    self.mesh: "RpMesh" = None

InstancedSector = struct InstancedSector
@dataclass  # was a struct
class InstancedSector:
    # Serial # - combination of elements contributing to
    # instanced data.  Enables us to detect when a re-instance is
    # necessary.
    self.serialNum: "RwUInt32" = None
    self.meshes = [None] * 1  # was InstancedMesh[1]
    /* The meshes :-) */

#
# local defines

MESSAGE = lambda _string: None
def RwDebugSendMessage(rwDEBUGMESSAGE, csl, _string):

    #
    # Functions

    void: "static" = None
instanceVerts(RxObjSpace3DVertex * instVerts, RpWorld * world __RWUNUSEDRELEASE__, RpWorldSector * sector, RwUInt32 vertSize)
    vert: "RxObjSpace3DVertex" = None
    numVerts: "RwUInt32" = None
    worldFlags: "RwUInt32" = None

    RWFUNCTION(RWSTRING("instanceVerts"))
    RWASSERT(instVerts)
    RWASSERT(world)
    RWASSERT(sector)

    worldFlags = RpWorldGetFlags(RWSRCGLOBAL(curWorld))

    # Do a full instance of the world
    if worldFlags & (rpWORLDTEXTURED | rpWORLDTEXTURED2):
        texCoords = sector.texCoords[0]

        numVerts = sector.numVertices
        vert = instVerts
        while numVerts -= 1:
            RxObjSpace3DVertexSetU(vert, texCoords.u)
            RxObjSpace3DVertexSetV(vert, texCoords.v)
            vert = (vert + vertSize)
            texCoords += 1

    if worldFlags & rpWORLDPRELIT:
        preLitLum = sector.preLitLum

        numVerts = sector.numVertices
        vert = instVerts
        while numVerts -= 1:
            RxObjSpace3DVertexSetPreLitColor(vert, preLitLum)
            vert = (vert + vertSize)
            preLitLum += 1
    else:
        opaqueBlack = [ 0, 0, 0, 255 ]

        numVerts = sector.numVertices
        vert = instVerts
        while numVerts -= 1:
            RxObjSpace3DVertexSetPreLitColor(vert, opaqueBlack)
            vert = (vert + vertSize)

    # Position and normals
    if worldFlags & rpWORLDNORMALS:
        normal = sector.normals

        numVerts = sector.numVertices
        vert = instVerts
        while numVerts -= 1:
            tempV: "RwV3d" = None

            RPV3DFROMVERTEXNORMAL(tempV, *normal)
            RxObjSpace3DVertexSetNormal(vert, tempV)

            vert = (vert + vertSize)
            normal += 1

        pos = sector.vertices

        numVerts = sector.numVertices
        vert = instVerts
        while numVerts -= 1:
            RxObjSpace3DVertexSetPos(vert, pos)
            vert = (vert + vertSize)
            pos += 1

    RWRETURNVOID()

void: "static" = None
instanceMeshes(InstancedMesh * meshes, RpMeshHeader * meshHeader, RxVertexIndex * dstIndices, RwUInt8 * dstVerts, RwUInt32 vertSize)
    numMeshes: "RwUInt32" = None
    mesh: "RpMesh" = None
    triStrip: "RwBool" = None
    RwUInt32 minVert, maxVert

    RWFUNCTION(RWSTRING("instanceMeshes"))
    RWASSERT(meshes)
    RWASSERT(meshHeader)

    numMeshes = meshHeader.numMeshes
    mesh = (meshHeader + 1)
    triStrip = (meshHeader.flags & rpMESHHEADERTRISTRIP) ? True : False

    minVert = 0
    while numMeshes -= 1:
        meshInds = mesh.indices
        numInds: "RwUInt32" = None

        meshes.indices = dstIndices
        meshes.sizeOfVert = vertSize
        meshes.material = mesh.material
        meshes.mesh = mesh

        # Build the triangles
        numInds = mesh.numIndices
        if meshHeader.flags & rpMESHHEADERUNINDEXED:
            # Unindexed primitives
            meshes.vertices =
            (RxObjSpace3DVertex *) & dstVerts[minVert * vertSize]
            meshes.numVerts = mesh.numIndices

            if triStrip:
                # Decompress into a trilist
                i: "RxVertexIndex" = None
                RWASSERT(meshInds == None)
                meshes.numIndices = (numInds - 2) * 3
                for i in range(0, (numInds - 2)):
                    *dstIndices = i + (i&1)
                    dstIndices += 1
                    *dstIndices = i + ((i&1)^1)
                    dstIndices += 1
                    *dstIndices = i + 2
                    dstIndices += 1
            else:
                meshes.numIndices = numInds
                if meshHeader.flags & rpMESHHEADERUNINDEXED:
                    i: "RxVertexIndex" = None
                    RWASSERT(meshInds == None)
                    for i in range(0, numInds):
                        *dstIndices = i
                        dstIndices += 1

            minVert += numInds
        else:
            minVert = 0xFFFF
            maxVert = 0x0000

            while numInds -= 1:
                ind = meshInds[numInds]

                # RWASSERT(0<=ind);

                minVert = (minVert < ind) ? minVert : ind
                maxVert = (maxVert > ind) ? maxVert : ind
            numInds = mesh.numIndices

            if triStrip:
                # Decompress into a trilist
                flip = 0

                meshes.numIndices = (numInds - 2) * 3
                while numInds > 2:
                    dstIndices[0] =
                    (meshInds[0 ^ flip] - minVert)
                    dstIndices[1] =
                    (meshInds[1 ^ flip] - minVert)
                    dstIndices[2] = (meshInds[2] - minVert)

                    # Check for bridging (degenerate) triangles that join
                    # several tristrips together into a single tristrips
                    if (dstIndices[0] == dstIndices[1]) or (dstIndices[0] == dstIndices[2]) or (dstIndices[1] == dstIndices[2]):
                        meshes.numIndices -= 3
                    else:
                        dstIndices += 3

                    meshInds += 1
                    numInds -= 1
                    flip ^= 1
            else:
                meshes.numIndices = numInds
                while numInds > 2:
                    dstIndices[0] = (meshInds[0] - minVert)
                    dstIndices[1] = (meshInds[1] - minVert)
                    dstIndices[2] = (meshInds[2] - minVert)

                    dstIndices += 3
                    meshInds += 3
                    numInds -= 3

            meshes.vertices =
            (RxObjSpace3DVertex *) & dstVerts[minVert * vertSize]
            meshes.numVerts = (maxVert - minVert) + 1

        meshes += 1
        mesh += 1

    RWRETURNVOID()

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# WorldSectorInstanceNodeFn

RwBool: "static" = None
def WorldSectorInstanceNodeFn(self, params):
    sector: "RpWorldSector" = None
    world: "RpWorld" = None
    repEntry: "RwResEntry" = None
    instancedSector = None
    dstIndices = None
    dstVerts: "RxObjSpace3DVertex" = None
    meshHeader: "RpMeshHeader" = None
    numMeshes: "RwUInt32" = None
    numVerts: "RwUInt32" = None
    instancedMesh: "InstancedMesh" = None
    totalNumTris: "RwUInt32" = None
    worldFlags: "RwUInt32" = None
    vertSize: "RwUInt32" = None
    source: "RwSurfaceProperties" = None
    RWFUNCTION(RWSTRING("WorldSectorInstanceNodeFn"))

    RWASSERT(None != self)

    sector = RxPipelineNodeParamGetData(params)
    RWASSERT(None != sector)

    # TODO: Bad for multithread/multiworld rendering.
    # SectorGetWorld() would be better.
    world = RWSRCGLOBAL(curWorld)
    RWASSERT(world)

    numVerts = sector.numVertices
    # If there ain't vertices, we cain't make packets...
    if numVerts <= 0:
        # Don't execute the rest of the pipeline
        RWRETURN(True)

    meshHeader = sector.mesh
    numMeshes = meshHeader.numMeshes
    # Early out if no meshes
    if numMeshes <= 0:
        # If the app wants to use plugin data to make packets, it
        # should use its own instancing function. If we have verts
        # here, we need meshes too in order to build a packet.
        RWRETURN(True)

    worldFlags = RpWorldGetFlags(world)
    repEntry = sector.repEntry

    # Figure out the best vertex size
    vertSize = RxObjSpace3DVertexNoUVsNoNormalsSize
    if worldFlags & rpWORLDNORMALS:
        vertSize = RxObjSpace3DVertexNoUVsSize
    if worldFlags & (rpWORLDTEXTURED | rpWORLDTEXTURED2):
        vertSize = RxObjSpace3DVertexFullSize

    # And how many triangles in total
    if meshHeader.flags & rpMESHHEADERTRISTRIP:
        totalNumTris = meshHeader.totalIndicesInMesh - (2 * numMeshes)
    else:
        totalNumTris = meshHeader.totalIndicesInMesh / 3

    if None != repEntry:
        # If anything has changed, we should re-instance
        instancedSector = (repEntry + 1)
        dstVerts = ( (RxObjSpace3DVertex *) instancedSector.meshes[numMeshes] )
        dstIndices = (RxVertexIndex *)
        ( (dstVerts) + numVerts*vertSize )
        if instancedSector.serialNum != meshHeader.serialNum:
            # Things have changed, destroy resources to force reinstance
            RwResourcesFreeResEntry(repEntry)
            repEntry = None

    if None == repEntry:
        size: "RwUInt32" = None

        size = ( len(InstancedSector) + ((numMeshes - 1) * len(InstancedMesh)) + (totalNumTris * 3 * len(RxVertexIndex)) + (numVerts * vertSize) )
        repEntry =
        RwResourcesAllocateResEntry(sector, sector.repEntry, size, None)
        RWASSERT(None != repEntry)

        # Extra header info
        instancedSector = (repEntry + 1)
        instancedSector.serialNum = meshHeader.serialNum

        dstVerts =
        (RxObjSpace3DVertex *) & instancedSector.meshes[numMeshes]
        dstIndices = (RxVertexIndex *)
        ( (dstVerts) + numVerts*vertSize )

        # Instance the verts and meshes
        instanceVerts(dstVerts, world, sector, vertSize)
        instanceMeshes(instancedSector.meshes, meshHeader, dstIndices, dstVerts, vertSize)

        # totalNumTris will have changed because instanceMeshes now strips
        # out degenerate triangles, so we update it (and yes, this means
        # the resource entry may be a little too big but we assume it's
        # just a little - if not, target your exporter output to this
        # platform, guys...)
        totalNumTris = instancedSector.meshes.numIndices / 3
    else:
        RwResourcesUseResEntry(repEntry)

    # Now build reference clusters into the RepEntry
    instancedMesh = instancedSector.meshes
    while numMeshes -= 1:
        packet: "RxPacket" = None
        RxCluster *objVerts, *indices, *meshState
        renderState: "RxCluster" = None
        meshData: "RxMeshStateVector" = None
        rsvp: "RxRenderStateVector" = None
        mat: "RpMaterial" = None
        MatCol: "RwRGBA" = None

        if (instancedMesh.numVerts > 0) and (instancedMesh.numIndices > 0):
            packet = RxPacketCreate(self)
            RWASSERT(None != packet)

            objVerts = RxClusterLockWrite(packet, 0, self)
            RWASSERT(None != objVerts)
            indices = RxClusterLockWrite(packet, 1, self)
            RWASSERT(None != indices)
            meshState = RxClusterLockWrite(packet, 2, self)
            RWASSERT(None != meshState)
            renderState = RxClusterLockWrite(packet, 3, self)
            RWASSERT(None != renderState)

            meshState =
            RxClusterInitializeData(meshState, 1, len(RxMeshStateVector))
            RWASSERT(None != meshState)
            renderState =
            RxClusterInitializeData(renderState, 1, len(RxRenderStateVector))
            RWASSERT(None != renderState)

            objVerts = RxClusterSetExternalData(objVerts, instancedMesh.vertices, instancedMesh.sizeOfVert, instancedMesh.numVerts)
            RWASSERT(None != objVerts)

            indices = RxClusterSetExternalData(indices, instancedMesh.indices, len(RxVertexIndex), instancedMesh.numIndices)
            RWASSERT(None != indices)

            mat = instancedMesh.material

            # Set up MeshState data for this packet
            meshData = RxClusterGetCursorData(meshState, RxMeshStateVector)
            RWASSERT(None != meshData)
            meshData.SourceObject = mat
            meshData.DataObject = RxPipelineNodeParamGetData(params)

            # Currently all we support, but should predicate on mesh contents
            meshData.PrimType = rwPRIMTYPETRILIST
            meshData.NumVertices = instancedMesh.numVerts
            meshData.NumElements = instancedMesh.numIndices / 3
            # Set up the Local to Camera matrix for this Sector
            meshData.Obj2Cam =
            ((RWSRCGLOBAL(curCamera)).viewMatrix)
            RwMatrixSetIdentity(meshData.Obj2World)
            source = RpMaterialGetSurfaceProperties(mat)
            RwSurfacePropertiesAssign(meshData.SurfaceProperties, source)
            meshData.Flags = worldFlags
            meshData.Texture = RpMaterialGetTexture(mat)

            MatCol = RpMaterialGetColor(mat)
            RwRGBAAssign(meshData.MatCol, MatCol)
            meshData.Pipeline = mat.pipeline
            meshData.ClipFlagsAnd = 0
            meshData.ClipFlagsOr = 0
            meshData.SourceMesh = instancedMesh.mesh

            meshState.numUsed += 1

            # Set up RenderState data for this packet
            rsvp = RxClusterGetCursorData(renderState, RxRenderStateVector)
            RWASSERT(None != rsvp)
            *rsvp = RXPIPELINEGLOBAL(defaultRenderState)
            if worldFlags & (rpWORLDTEXTURED|rpWORLDTEXTURED2):
                texture = meshData.Texture

                if texture:
                    rsvp.TextureRaster = RwTextureGetRaster(texture)
                    rsvp.AddressModeU = RwTextureGetAddressingU(texture)
                    rsvp.AddressModeV = RwTextureGetAddressingV(texture)
                    rsvp.FilterMode = RwTextureGetFilterMode(texture)

            renderState.numUsed += 1

            # we like transparent objects too
            if meshData.MatCol.alpha != 255:
                rsvp.Flags |= rxRENDERSTATEFLAG_VERTEXALPHAENABLE

            # Ready for next mesh
            RxPacketDispatch(packet, 0, self)

        instancedMesh += 1

    # #ifdef RWMETRICS
    # Now update our metrics statistics
    RWSRCGLOBAL(metrics).numVertices += RpWorldSectorGetNumVertices(sector)
    RWSRCGLOBAL(metrics).numTriangles += RpWorldSectorGetNumTriangles(sector)
    # #endif

    RWRETURN(True)

#
# \ingroup rtgencpipe
# \ref RxNodeDefinitionGetWorldSectorInstance returns a pointer to a node
# to instance a world sector
#
# RpWorldSectors are split into RpMeshes when created by an exporter. There
# should be one mesh per material used in the world sector. It is a
# requirement of the new flexible pipeline scheme that packets of geometry
# be entirely self-contained and this has the following ramifications:
# vertices at material boundaries within an RpWorldSector must be duplicated
# and vertices in the world sector's vertex array must be sorted on material,
# so that the runs of vertices for each material are contiguous and mutually
# disjoint. This arrangement of world sectors is currently guaranteed by all
# RW exporters.
#
# The node will instance the world sector into a RwResEntry (a block of
# memory in the resources arena) so that hopefully it can be cached in this
# ready-to-render format and reused for several frames. This RwResEntry will
# be big enough to hold all the object-space vertices and triangles for all
# the meshes in the world-sector. When parts of the world-sector's data
# change, the entire world sector is reinstanced.
#
# Depending on the flags of the RpWorld which is the parent of the world
# sector, an appropriate size of object-space vertex is chosen. If the world
# sector is not textured, a smaller vertex can be used (we basically truncate
# the vertex since we have put UVs at the end). If it also has no normals (is
# not lit) then an even smaller vertex can be used. The size of the
# appropriate vertex is used as the stride of the object-space vertex cluster.
# If the world-sector is pre-lit, we copy pre-lighting values into the
# object-space vertices, otherwise we initialize them to {0, 0, 0, 255}. If
# the geometry is textured, we copy in RxUVs. If the geometry has normals
# (is lit), we copy in normals.
#
# Indices are currently created as triangle lists even if the world sector
# was originally formed of triangle strips. When we have a comprehensive set
# of nodes that can handle triangle-strip-indexed geometry, this will change.
#
# The object-space vertex cluster and triangles cluster of each packet
# references the vertex/triangle data in the RwResEntry and hence these
# clusters are marked as rxCLFLAGS_EXTERNAL.
#
# The mesh state cluster is created on the RxHeap for each packet, and
# its initialized with a pointer to the RpMaterial of the packet's associated
# mesh in the SourceObject entry, the material's color in MatCol, its
# texture (if any) in Texture and a pointer to its material pipeline in
# Pipeline. The primitive type is currently set to triangle list as mentioned
# above. The Obj2Cam matrix is initialized from the current camera's frame
# and the Obj2World matrix is set to the identity. The surface properties are
# set from those of the owning RpWorld and the flags of the world are also
# copied in to the mesh state. The NumVertices and NumElements (number of
# triangles) values are set to the appropriate value for this mesh and the
# CliFlagsAnd and ClipFlagsOr values are both initialized to zero.
#
# The render state cluster is initialized to the default render state and
# then the texture settings are overridden if the mesh's material has a
# texture. If the material's alpha value is not 255 then vertex alpha is
# enabled in the render state's flags.
#
# The node has one output, through which the instanced geometry passes.
# The input requirements of this node:
# \li RxClObjSpace3DVertices - don't want
# \li RxClIndices            - don't want
# \li RxClMeshState          - don't want
# \li RxClRenderState        - don't want
#
# The characteristics of this node's first output:
# \li RxClObjSpace3DVertices - valid
# \li RxClIndices            - valid
# \li RxClMeshState          - valid
# \li RxClRenderState        - valid
#
# \return pointer to a node to instance a world sector
#
# \see RxNodeDefinitionGetAtomicEnumerateLights
# \see RxNodeDefinitionGetAtomicInstance
# \see RxNodeDefinitionGetFastPathSplitter
# \see RxNodeDefinitionGetLight
# \see RxNodeDefinitionGetMaterialScatter
# \see RxNodeDefinitionGetPostLight
# \see RxNodeDefinitionGetPreLight
# \see RxNodeDefinitionGetWorldSectorEnumerateLights

RxNodeDefinition *
def RxNodeDefinitionGetWorldSectorInstance():
    # note to the uninitiated: when initializing structures in C,
    # it is not necessary to specify values for all the fields;
    # fields not explicitly initialized are set to zero.
    # node specifications typically make free with this facility in a manner
    # similar to the optional arguments feature of C++

    gNodeClusters = [ /* */

NUMCLUSTERSOFINTEREST = True
((len(gNodeClusters))/(len(gNodeClusters[0])))

gNodeReqs = [ /* */
rxCLREQ_DONTWANT,
rxCLREQ_DONTWANT,
rxCLREQ_DONTWANT,
rxCLREQ_DONTWANT

_Output = RWSTRING("Output")
gNodeOut1 = [ /* */
rxCLVALID_VALID,
rxCLVALID_VALID,
rxCLVALID_VALID,
rxCLVALID_VALID

gNodeOuts = [ /* */
    _Output, /* Name */
    gNodeOut1, /* OutputClusters */
    rxCLVALID_INVALID /* AllOtherClusters */

NUMOUTPUTS = True
((len(gNodeOuts))/(len(gNodeOuts[0])))

static RwChar _WorldSectorInstance_csl[] =
def RWSTRING(csl): ...

nodeWorldSectorInstanceCSL = [ /* */
_WorldSectorInstance_csl, /* Name */
{ /* nodemethods */
WorldSectorInstanceNodeFn, /* +nodebody -= 1 */
None,
None,
None,
None,
None,
None
,
{ /* Io */
NUMCLUSTERSOFINTEREST, /* +NumClustersOfInterest -= 1 */
gNodeClusters, /* +ClustersOfInterest -= 1 */
gNodeReqs, /* +InputRequirements -= 1 */
NUMOUTPUTS, /* +NumOutputs -= 1 */
gNodeOuts /* +Outputs -= 1 */
,
0,
False,
0

def RWAPIFUNCTION(RxNodeDefinitionGetWorldSectorInstance): ...

# RWMESSAGE((RWSTRING("Pipeline II node")));

def RWRETURN(nodeWorldSectorInstanceCSL): ...
