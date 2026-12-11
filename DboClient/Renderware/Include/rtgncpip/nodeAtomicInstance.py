# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgncpip/nodeAtomicInstance.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtgncpip/nodeAtomicInstance.c` (868 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# nodeAtomicInstance
# Instancing a world atomic
#
# Copyright (c) Criterion Software Limited
#
# *
# module : nodeAtomicInstance.c                                            *
# *
# purpose: yawn...                                                         *
# *

#
# includes

import rwcore  # surely this is on PyPI
import rpdbgerr  # surely this is on PyPI
from rpworld import *  # noqa: F403 (it is fine)
from p2stdclsw import *  # noqa: F403 (it is fine)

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

InstancedAtomic = struct InstancedAtomic
@dataclass  # was a struct
class InstancedAtomic:
    self.serialNum: "RwUInt32" = None
    /* Serial # - combination of
    * elements contributing to
    * instanced data. Enables us to
    * detect when a re-instance is
    * necessary.
    */

    self.meshes = [None] * 1  # was InstancedMesh[1]
    /* The meshes :-) */

#
# local defines

MESSAGE = lambda _string: None
def RwDebugSendMessage(rwDEBUGMESSAGE, csl, _string):

    #
    # Functions

    void: "static" = None
instanceVertPos(RxObjSpace3DVertex *instVerts, RpAtomic *atomic, RpGeometry *geom, RwUInt32 vertSize)
    interp: "RpInterpolator" = None
    RwInt32 startMT, endMT
    numVerts: "RwInt32" = None
    zeroNormal = [(0.0),
    (0.0),
    (0.0)}

    RWFUNCTION(RWSTRING("instanceVertPos"))
    RWASSERT(instVerts)
    RWASSERT(atomic)
    RWASSERT(geom)

    interp = atomic.interpolator
    startMT = interp.startMorphTarget
    endMT = interp.endMorphTarget
    numVerts = geom.numVertices

    if (startMT >= geom.numMorphTargets) or (endMT >= geom.numMorphTargets):
        # Clamp to in range
        startMT = endMT = 0

    if startMT == endMT:
        morphTarget = &geom.morphTarget[startMT]
        pos = morphTarget.verts

        if rpGEOMETRYNORMALS & RpGeometryGetFlags(geom):
            normal = morphTarget.normals

            while numVerts -= 1:
                RxObjSpace3DVertexSetPos(instVerts, pos)
                RxObjSpace3DVertexSetNormal(instVerts, normal)
                pos += 1
                normal += 1
                instVerts =
                (instVerts + vertSize)
        else:
            while numVerts -= 1:
                RxObjSpace3DVertexSetPos(instVerts, pos)
                RxObjSpace3DVertexSetNormal(instVerts, zeroNormal)
                pos += 1
                instVerts = (instVerts + vertSize)
    else:
        # Interpolate
        morphTarget1 = &geom.morphTarget[startMT]
        morphTarget2 = &geom.morphTarget[endMT]
        pos1 = morphTarget1.verts
        pos2 = morphTarget2.verts
        scale = interp.recipTime * interp.position

        if rpGEOMETRYNORMALS & RpGeometryGetFlags(geom):
            normal1 = morphTarget1.normals
            normal2 = morphTarget2.normals

            while numVerts -= 1:
                tempV: "RwV3d" = None

                RwV3dSub(tempV, pos2, pos1)
                RwV3dScale(tempV, tempV, scale)
                RwV3dAdd(tempV, tempV, pos1)
                RxObjSpace3DVertexSetPos(instVerts, tempV)

                RwV3dSub(tempV, normal2, normal1)
                RwV3dScale(tempV, tempV, scale)
                RwV3dAdd(tempV, tempV, normal1)
                RxObjSpace3DVertexSetNormal(instVerts, tempV)

                pos1 += 1
                pos2 += 1
                normal1 += 1
                normal2 += 1
                instVerts = (instVerts + vertSize)
        else:
            while numVerts -= 1:
                tempV: "RwV3d" = None

                RwV3dSub(tempV, pos2, pos1)
                RwV3dScale(tempV, tempV, scale)
                RwV3dAdd(tempV, tempV, pos1)
                RxObjSpace3DVertexSetPos(instVerts, tempV)
                RxObjSpace3DVertexSetNormal(instVerts, zeroNormal)

                pos1 += 1
                pos2 += 1
                instVerts = (instVerts + vertSize)

    RWRETURNVOID()

void: "static" = None
instanceVerts(RxObjSpace3DVertex *instVerts, RpAtomic *atomic, RpGeometry *geom, RwUInt32 vertSize)
    vert: "RxObjSpace3DVertex" = None
    numVerts: "RwUInt32" = None
    geomFlags: "RwUInt32" = None

    RWFUNCTION(RWSTRING("instanceVerts"))
    RWASSERT(instVerts)
    RWASSERT(atomic)
    RWASSERT(geom)

    geomFlags = RpGeometryGetFlags(geom)

    # Do a full instance of the geometry
    if geomFlags & rpGEOMETRYTEXTURED:
        const RwTexCoords *texCoords =
        RpGeometryGetVertexTexCoords(geom, rwTEXTURECOORDINATEINDEX0)

        numVerts = geom.numVertices
        vert = instVerts
        while numVerts -= 1:
            RxObjSpace3DVertexSetU(vert, texCoords.u)
            RxObjSpace3DVertexSetV(vert, texCoords.v)
            vert = (vert + vertSize)
            texCoords += 1

    if geomFlags & rpGEOMETRYPRELIT:
        preLitLum = geom.preLitLum

        numVerts = geom.numVertices
        vert = instVerts
        while numVerts -= 1:
            RxObjSpace3DVertexSetPreLitColor(vert, preLitLum)
            vert = (vert + vertSize)
            preLitLum += 1
    else:
        opaqueBlack = [0, 0, 0, 255]

        numVerts = geom.numVertices
        vert = instVerts
        while numVerts -= 1:
            RxObjSpace3DVertexSetPreLitColor(vert, opaqueBlack)
            vert = (vert + vertSize)

    # Position and normal
    instanceVertPos(instVerts, atomic, geom, vertSize)

    RWRETURNVOID()

void: "static" = None
instanceMeshes(InstancedMesh *meshes, RpMeshHeader * meshHeader, RxVertexIndex *dstIndices, RwUInt8 *dstVerts, RwUInt32 vertSize)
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

            meshes.vertices =
            (RxObjSpace3DVertex *) & dstVerts[minVert * vertSize]
            meshes.numVerts = (maxVert - minVert) + 1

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

        meshes += 1
        mesh += 1

    RWRETURNVOID()

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# AtomicInstanceNode

RwBool: "static" = None
def AtomicInstanceNode(self, params):
    atomic: "RpAtomic" = None
    geom: "RpGeometry" = None
    repEntry: "RwResEntry" = None
    repEntryOwner: "RwResEntry" = None
    owner: "void" = None
    instancedAtomic = None
    dstIndices = None
    dstVerts = None
    meshHeader: "RpMeshHeader" = None
    numMeshes: "RwUInt32" = None
    numVerts: "RwUInt32" = None
    interpolator: "RpInterpolator" = None
    instancedMesh: "InstancedMesh" = None
    totalNumTris: "RwUInt32" = None
    geomFlags: "RwUInt32" = None
    vertSize: "RwUInt32" = None
    source: "RwSurfaceProperties" = None
    RWFUNCTION(RWSTRING("AtomicInstanceNode"))

    RWASSERT(None != self)

    atomic = RxPipelineNodeParamGetData(params)
    RWASSERT(None != atomic)

    geom = RpAtomicGetGeometry(atomic)
    RWASSERT(None != geom)

    numVerts = geom.numVertices
    # If there ain't vertices, we cain't make packets...
    if numVerts <= 0:
        # Don't execute the rest of the pipeline
        RWRETURN(True)

    meshHeader = geom.mesh
    numMeshes = meshHeader.numMeshes
    # Early out if no meshes
    if numMeshes <= 0:
        # If the app wants to use plugin data to make packets, it
        # should use its own instancing function. If we have verts
        # here, we need meshes too in order to build a packet.
        RWRETURN(True)

    geomFlags = RpGeometryGetFlags(geom)
    interpolator = atomic.interpolator

    # If the geometry has more than one morph target the resEntry in the
    # atomic is used else the resEntry in the geometry
    if RpGeometryGetNumMorphTargets(geom) != 1:
        owner = atomic
        repEntryOwner = atomic.repEntry
        repEntry = atomic.repEntry
    else:
        owner = geom
        repEntryOwner = geom.repEntry
        repEntry = geom.repEntry

    # Figure out the best vertex size
    vertSize = RxObjSpace3DVertexNoUVsNoNormalsSize
    if geomFlags & rpGEOMETRYNORMALS:
        vertSize = RxObjSpace3DVertexNoUVsSize
    if geomFlags & rpGEOMETRYTEXTURED:
        vertSize = RxObjSpace3DVertexFullSize

    # And how many triangles in total
    if meshHeader.flags & rpMESHHEADERTRISTRIP:
        totalNumTris = meshHeader.totalIndicesInMesh - (2*numMeshes)
    else:
        totalNumTris = meshHeader.totalIndicesInMesh / 3

    if None != repEntry:
        # If anything has changed, we should re-instance
        instancedAtomic = (repEntry + 1)
        dstVerts =
        (RxObjSpace3DVertex *)&instancedAtomic.meshes[numMeshes]
        dstIndices =
        ((dstVerts) + (numVerts * vertSize))
        if instancedAtomic.serialNum != meshHeader.serialNum:
            # Things have changed, destroy resources to force reinstance
            RwResourcesFreeResEntry(repEntry)
            repEntry = None

    if not repEntry:
        size: "RwUInt32" = None

        size = ( len(InstancedAtomic) + ((numMeshes-1) * len(InstancedMesh)) + (numVerts * vertSize) + (totalNumTris * 3 * len(RxVertexIndex)))

        repEntry =
        RwResourcesAllocateResEntry(owner, repEntryOwner, size, None)
        RWASSERT(None != repEntry)

        # Extra header info
        instancedAtomic = (repEntry + 1)
        instancedAtomic.serialNum = meshHeader.serialNum

        dstVerts =
        (RxObjSpace3DVertex *)&instancedAtomic.meshes[numMeshes]
        dstIndices =
        ((dstVerts) + (numVerts * vertSize))

        # Instance the verts and meshes
        instanceVerts(dstVerts, atomic, geom, vertSize)
        instanceMeshes(instancedAtomic.meshes, meshHeader, dstIndices, dstVerts, vertSize)

        # All clean now
        geom.lockedSinceLastInst = 0
    else:
        dirtyFlags = geom.lockedSinceLastInst

        RwResourcesUseResEntry(repEntry)

        # If verts/normals are only thing to change, reinstance just those
        if interpolator.flags & rpINTERPOLATORDIRTYINSTANCE:
            dirtyFlags |= rpGEOMETRYLOCKVERTICES|rpGEOMETRYLOCKNORMALS
            interpolator.flags &= ~rpINTERPOLATORDIRTYINSTANCE

        match dirtyFlags:
            case (rpGEOMETRYLOCKVERTICES):
                case (rpGEOMETRYLOCKNORMALS):
                    case (rpGEOMETRYLOCKVERTICES|rpGEOMETRYLOCKNORMALS):
                        instanceVertPos(dstVerts, atomic, geom, vertSize)
                        break
            case (0):
                break
            case _:
                instanceVerts(dstVerts, atomic, geom, vertSize)
                instanceMeshes(instancedAtomic.meshes, meshHeader, dstIndices, dstVerts, vertSize)
                break

        geom.lockedSinceLastInst = 0

    # Now build reference clusters into the RepEntry
    instancedMesh = instancedAtomic.meshes
    while numMeshes -= 1:
        packet: "RxPacket" = None
        RxCluster *objVerts, *indices, *meshState, *renderState
        meshData: "RxMeshStateVector" = None
        rsvp: "RxRenderStateVector" = None
        defaultRsvp: "RxRenderStateVector" = None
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

            meshState = RxClusterInitializeData( meshState, 1, len(RxMeshStateVector))
            RWASSERT(None != meshState)
            renderState = RxClusterInitializeData( renderState, 1, len(RxRenderStateVector))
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
            # Currently all we support, but
            # should predicate on mesh contents
            meshData.PrimType = rwPRIMTYPETRILIST
            meshData.NumVertices = instancedMesh.numVerts
            meshData.NumElements = instancedMesh.numIndices / 3
            # Set up the Local to Camera matrix for this Atomic
            meshData.Obj2Cam = *RwFrameGetLTM(RpAtomicGetFrame(atomic))
            # TODO: global camera bad for multithreading with multiple cameras
            RwMatrixTransform(meshData.Obj2Cam, &((RWSRCGLOBAL(curCamera)).viewMatrix), rwCOMBINEPOSTCONCAT)
            meshData.Obj2World = *RwFrameGetLTM(RpAtomicGetFrame(atomic))
            source = RpMaterialGetSurfaceProperties(mat)
            RwSurfacePropertiesAssign(meshData.SurfaceProperties, source)

            meshData.Flags = geomFlags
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

            defaultRsvp = RXPIPELINEGLOBAL(defaultRenderState)
            RxRenderStateVectorAssign(rsvp, defaultRsvp)

            if geomFlags & rpGEOMETRYTEXTURED:
                texture = meshData.Texture

                if None != texture:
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
    RWSRCGLOBAL(metrics).numVertices += RpGeometryGetNumVertices(geom)
    RWSRCGLOBAL(metrics).numTriangles += RpGeometryGetNumTriangles(geom)
    # #endif

    RWRETURN(True)

#
# \ingroup rtgencpipe
# \ref RxNodeDefinitionGetAtomicInstance returns a pointer to a node
# to instance an atomic
#
# RpGeometrys are split into RpMeshes when RpGeometryUnlock is called. There
# should be one mesh per material used in the geometry. It is a requirement
# of the new flexible pipeline scheme that packets of geometry be entirely
# self-contained and this has the following ramifications: vertices at
# material boundaries within an RpGeometry must be duplicated and vertices
# in the geometry's vertex array must be sorted on material, so that the
# runs of vertices for each material are contiguous and mutually disjoint.
# This arrangement of geometries is currently guaranteed by all RW
# exporters as well as RpGeometryStreamWrite. If you procedurally generate
# geometry in your application and have more than one material assigned to
# that geometry, be careful that you comply with the above requirements. If
# possible, generate the geometry once, save it to disk and load it up at
# the beginning of the app rather than re-generating it every time the app
# is run.
#
# The node will instance the geometry into a RwResEntry (a block of memory
# in the resources arena) so that hopefully it can be cached in this
# ready-to-render format and reused for several frames. This RwResEntry will
# be big enough to hold all the object-space vertices and triangles for all
# the meshes in the geometry. When parts of the geometry's data change, these
# will need to be reinstanced. Sometimes this involves modifying only vertex
# data (say vertex colors or texture coords) but sometimes it involves
# reinstancing triangles or the entire RwResEntry. If the geometry has more
# than one RpMorphTarget then vertex positions and normals will need to be
# reinstanced every frame the animation progresses - interpolation between
# RpMorphTargets is performed here.
#
# Depending on the flags of the RpGeometry, an appropriate size of
# object-space vertex is chosen. If the geometry is not textured, a smaller
# vertex can be used (we basically truncate the vertex since we have put UVs
# at the end). If it also has no normals (is not lit) then an even smaller
# vertex can be used. The size of the appropriate vertex is used as the
# stride of the object-space vertex cluster. If the geometry is pre-lit, we
# copy pre-lighting values into the object-space vertices, otherwise we
# initialize them to {0, 0, 0, 255}. If the geometry is textured, we copy in
# RxUVs. If the geometry has normals (is lit), we copy in normals.
#
# Indices are currently created as triangle lists even if the geometry was
# originally formed of triangle strips. When we have a comprehensive set of
# nodes that can handle triangle-strip-indexed geometry, this will change.
#
# The object-space vertex cluster and indices cluster of each packet
# references the vertex/index data in the RwResEntry and hence these
# clusters are marked as rxCLFLAGS_EXTERNAL.
#
# The mesh state cluster is created on the RxHeap for each packet, and
# its initialized with a pointer to the RpMaterial of the packet's associated
# mesh in the SourceObject entry, the material's color in MatCol, its
# texture (if any) in Texture and a pointer to its material pipeline in
# Pipeline. The primitive type is currently set to triangle list as mentioned
# above. The Obj2Cam and Obj2World matrices are initialized from the atomic's
# frame and the current camera's frame. The surface properties are set from
# those of the geometry and the flags of the geometry are also copied in to
# the mesh state. The NumVertices and NumElements (number of triangles)
# values are set to the appropriate value for this mesh and the CliFlagsAnd
# and ClipFlagsOr values are both initialized to zero.
#
# The render state cluster is initialized to the default render state and
# then the texture settings are overridden if the mesh's material has a
# texture. If the material's alpha value is not 255 then vertex alpha is
# enabled in the render state's flags.
#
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
# \return pointer to a node to instance an atomic
#
# \see RxNodeDefinitionGetAtomicEnumerateLights
# \see RxNodeDefinitionGetFastPathSplitter
# \see RxNodeDefinitionGetLight
# \see RxNodeDefinitionGetMaterialScatter
# \see RxNodeDefinitionGetPostLight
# \see RxNodeDefinitionGetPreLight
# \see RxNodeDefinitionGetWorldSectorEnumerateLights
# \see RxNodeDefinitionGetWorldSectorInstance

RxNodeDefinition *
def RxNodeDefinitionGetAtomicInstance():
    N1clofinterest = [ /* */
    {&RxClRenderState, rxCLALLOWABSENT, rxCLRESERVED} }

    NUMCLUSTERSOFINTEREST = True
    ((len(N1clofinterest))/(len(N1clofinterest[0])))

    N1inputreqs = [ /* */
    rxCLREQ_DONTWANT,
    rxCLREQ_DONTWANT,
    rxCLREQ_DONTWANT,
    rxCLREQ_DONTWANT }

    _AtomicInstanceOut = RWSTRING("AtomicInstanceOut")
    N1outcl1 = [ /* */
    rxCLVALID_VALID,
    rxCLVALID_VALID,
    rxCLVALID_VALID,
    rxCLVALID_VALID }

    N1outputs = [ /* */
    {_AtomicInstanceOut,
    N1outcl1,
    rxCLVALID_NOCHANGE} }

    NUMOUTPUTS = True
    ((len(N1outputs))/(len(N1outputs[0])))

    _AtomicInstance_csl = RWSTRING("AtomicInstance.csl")

    nodeAtomicInstanceCSL = [ /* */
    _AtomicInstance_csl,
        AtomicInstanceNode,
        None,
        None,
        None,
        None,
        None,
        None
    ,
        NUMCLUSTERSOFINTEREST,
        N1clofinterest,
        N1inputreqs,
        NUMOUTPUTS,
        N1outputs
    ,
    0,
    False,
    0

def RWAPIFUNCTION(RxNodeDefinitionGetAtomicInstance): ...

# RWMESSAGE((RWSTRING("Pipeline II node")));

def RWRETURN(nodeAtomicInstanceCSL): ...
