# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchmatfx/d3d8/noded3d8patchatomicinstance.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatchmatfx/d3d8/noded3d8patchatomicinstance.c` (1139 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rppatch import *  # noqa: F403 (it is fine)

from patch import *  # noqa: F403 (it is fine)
from patchatomic import *  # noqa: F403 (it is fine)
from patchmesh import *  # noqa: F403 (it is fine)

from noded3d8patchatomicinstance import *  # noqa: F403 (it is fine)

FLOATASINT = lambda f: (*((const RwInt32 *)&(f)))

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
# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================

PATCHPASSTHROUGH = 1

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

#
# _rwD3D8PatchGetNumTotalVertices
#
# Purpose:
#
# On entry:
#
# On exit :
RwUInt32
_rwD3D8PatchGetNumTotalVertices(const RwResEntry *repEntry)
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    numMeshes: "RwInt32" = None
    numVerts: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rwD3D8PatchGetNumTotalVertices"))

    # Get the instanced data
    resEntryHeader = (repEntry + 1)
    instancedData = (resEntryHeader + 1)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes

    numVerts = 0
    while numMeshes -= 1:
        numVerts += instancedData.numVertices

        instancedData += 1

    RWRETURN(numVerts)

#
# _rwD3D8PatchDestroyVertexBuffer
#
# Destroy all the buffer memory
#
# Inputs :
# Outputs :
void
_rwD3D8PatchDestroyVertexBuffer( RwResEntry *repEntry )
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    vertexBuffer: "LPDIRECT3DVERTEXBUFFER8" = None
    numMeshes: "RwUInt32" = None
    fvf: "RwUInt32" = None
    stride: "RwUInt32" = None
    numVertices: "RwUInt32" = None
    baseIndex: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rwD3D8PatchDestroyVertexBuffer"))

    resEntryHeader = (repEntry + 1)

    # Get the instanced data structures
    instancedData = (resEntryHeader + 1)

    # Save shared data
    vertexBuffer = instancedData.vertexBuffer
    fvf = instancedData.vertexShader
    stride = instancedData.stride
    baseIndex = (instancedData.baseIndex - instancedData.minVert)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes
    numVertices = 0

    while numMeshes -= 1:
        # Destroy the index buffer
        if instancedData.indexBuffer:
            IDirect3DIndexBuffer8_Release(instancedData.indexBuffer)
            instancedData.indexBuffer = None

        instancedData.vertexBuffer = None

        numVertices += instancedData.numVertices

        # On to the next RxD3D8InstanceData
        instancedData += 1

    # Destroy the only one vertex buffer that we have
    if vertexBuffer:
        _rxD3D8VertexBufferManagerDestroy(fvf, stride * numVertices, vertexBuffer, baseIndex)

    RWRETURNVOID()

#
# _rpD3D8PatchInstanceAtomic
#
# Generate the atomic refinememt.
#
# Inputs:
# Outputs:
RwBool
_rpD3D8PatchInstanceAtomic( RpPatchInstanceAtomic *instAtomic, RpGeometry *geom, RwInt32 res )
    meshHeader: "RpMeshHeader" = None
    mesh: "RpMesh" = None

    instMesh: "RpPatchInstanceMesh" = None

    cptMatrix: "RtBezierMatrix" = None

    base: "RwInt32" = None
    firstpatch: "RwInt32" = None
    i: "RwInt32" = None
    j: "RwInt32" = None
    k: "RwInt32" = None
    l: "RwInt32" = None
    minVert: "RwInt32" = None
    numCtrlIndices: "RwInt32" = None
    numMesh: "RwInt32" = None
    numQuadIndices: "RwInt32" = None
    numQuadVerts: "RwInt32" = None
    numTriIndices: "RwInt32" = None
    numTriVerts: "RwInt32" = None
    numTextureCoords: "RwInt32" = None
    numTextureCoordsPatch: "RwInt32" = None

    cptTexCoords = [None] * 4  # was RwTexCoords[4]
    vert: "RwV3d" = None
    nrm: "RwV3d" = None
    preLit: "RwRGBA" = None

    meshFlags: "RpPatchMeshFlag" = None
    stride: "RwUInt32" = None
    pt: "RwUInt8" = None
    cptIdx: "RxVertexIndex" = None
    idx: "RxVertexIndex" = None

    numMeshResult: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpD3D8PatchInstanceAtomic"))

    vert = geom.morphTarget[0].verts
    nrm = geom.morphTarget[0].normals
    preLit = geom.preLitLum

    meshHeader = geom.mesh
    mesh = ((meshHeader + 1) + meshHeader.firstMeshOffset)
    numMesh = meshHeader.numMeshes

    meshFlags = instAtomic.meshFlags
    stride = instAtomic.stride
    pt = instAtomic.vertices
    idx = instAtomic.indices
    instMesh = instAtomic.meshes
    numTextureCoordsPatch = _rpPatchMeshFlagGetNumTexCoords(meshFlags)

    numMeshResult = meshHeader.numMeshes

    # Calculate patch result info
    numQuadIndices = PATCHQUADNUMINDEX((res + 1))
    numQuadVerts = PATCHQUADNUMVERT((res + 1))
    numTriIndices = PATCHTRINUMINDEX((res + 1))
    numTriVerts = PATCHTRINUMVERT((res + 1))
    minVert = 0

    numTextureCoords = RpGeometryGetNumTexCoordSets(geom)

    #
    # We write an index for tri patches for odd number of patches.
    # This is to preserve the winding order.
    if res & 0x01:
        numTriIndices += 1

    while numMesh:
        firstpatch = 1
        base = 0
        instMesh.indices = idx
        instMesh.material = mesh.material
        instMesh.mesh = mesh
        instMesh.numIndices = 0
        instMesh.minVert = minVert
        instMesh.numVerts = 0

        # Extract the quad control points from the mesh index.
        numCtrlIndices = mesh.numIndices
        if numCtrlIndices:
            cptIdx = mesh.indices
            while numCtrlIndices > 0:
                isTriPatch = False
                addMesh = False
                vertex = pt

                # We use the fifth texCoords to flag if its a quad or tri
                # patch
                if numTextureCoords and geom.texCoords[0][cptIdx[5]].u != (RwReal)0.0:
                    isTriPatch = True

                    # Check triangles limit
                    if (instMesh.numIndices + numTriIndices) > 65535:
                        addMesh = True
                else:
                    # Check triangles limit
                    if (instMesh.numIndices + numQuadIndices) > 65535:
                        addMesh = True

                if addMesh and numMeshResult < instAtomic.numMeshes:
                    instMesh += 1

                    firstpatch = 1
                    base = 0
                    instMesh.indices = idx
                    instMesh.material = mesh.material
                    instMesh.mesh = mesh
                    instMesh.numIndices = 0
                    instMesh.minVert = minVert
                    instMesh.numVerts = 0

                    numMeshResult += 1

                # Duplicate the last index of the previous and the first
                # index of the next patch. This connects the two together
                # into a single tristrip.
                if not firstpatch:
                    idx[0] = idx[-1]
                    idx[1] = base
                    idx += 2
                    instMesh.numIndices += 2

                if isTriPatch:
                    # Tri patch.

                    # Set up the control point array.
                    l = 0
                    for j in range(0, 4):
                        for i in range(0, (4 - j)):
                            k = cptIdx[l]
                            cptMatrix[i][j].x = vert[k].x
                            cptMatrix[i][j].y = vert[k].y
                            cptMatrix[i][j].z = vert[k].z
                            l += 1

                        while True:  # was: for(; i < 4; i++)  TODO(snake): figure out what this loop does
                            cptMatrix[i][j].x = (RwReal) 0.0
                            cptMatrix[i][j].y = (RwReal) 0.0
                            cptMatrix[i][j].z = (RwReal) 0.0

                    _rpPatchRefineTriVector( vertex, stride, cptMatrix, res)

                    vertex += len(RwV3d)

                    # Set up the normals
                    if meshFlags & rpPATCHMESHNORMALS:
                        if nrm != None:
                            l = 0
                            for j in range(0, 4):
                                for i in range(0, (4 - j)):
                                    k = cptIdx[l]
                                    cptMatrix[i][j].x = nrm[k].x
                                    cptMatrix[i][j].y = nrm[k].y
                                    cptMatrix[i][j].z = nrm[k].z
                                    l += 1

                                while True:  # was: for(; i < 4; i++)  TODO(snake): figure out what this loop does
                                    cptMatrix[i][j].x = (RwReal) 0.0
                                    cptMatrix[i][j].y = (RwReal) 0.0
                                    cptMatrix[i][j].z = (RwReal) 0.0

                            _rpPatchRefineTriVector( vertex, stride, cptMatrix, res )

                        vertex += len(RwV3d)

                    # Set up the prelit.
                    if meshFlags & rpPATCHMESHPRELIGHTS:
                        if preLit != None:
                            l = 0
                            for j in range(0, 4):
                                for i in range(0, (4 - j)):
                                    k = cptIdx[l]
                                    cptMatrix[i][j].z = preLit[k].red
                                    cptMatrix[i][j].y = preLit[k].green
                                    cptMatrix[i][j].x = preLit[k].blue
                                    cptMatrix[i][j].w = preLit[k].alpha
                                    l += 1

                                while True:  # was: for(; i < 4; i++)  TODO(snake): figure out what this loop does
                                    cptMatrix[i][j].x = (RwReal) 0.0
                                    cptMatrix[i][j].y = (RwReal) 0.0
                                    cptMatrix[i][j].z = (RwReal) 0.0
                                    cptMatrix[i][j].w = (RwReal) 0.0

                            _rpPatchRefineTriColor( vertex, stride, cptMatrix, res )

                        vertex += len(RwRGBA)

                    # Set up the texccords.
                    for i in range(0, numTextureCoords and i < numTextureCoordsPatch):
                        texCoords = geom.texCoords[i]

                        cptTexCoords[0] = texCoords[cptIdx[0]]
                        cptTexCoords[1] = texCoords[cptIdx[9]]
                        cptTexCoords[2] = texCoords[cptIdx[3]]

                        _rpPatchRefineTriTexCoords( vertex, stride, cptTexCoords, res )

                        vertex += len(RwTexCoords)

                    _rpPatchGenerateTriIndex(idx, base, res)

                    base += numTriVerts
                    pt += numTriVerts * stride
                    idx += numTriIndices
                    instMesh.numVerts += numTriVerts
                    instMesh.numIndices += numTriIndices
                    minVert += numTriVerts
                    firstpatch = 0
                else:
                    # Quad patch.

                    # Set up the control point array.
                    for i in range(0, 4):
                        for j in range(0, 4):
                            k = cptIdx[(j << 2) + i]
                            cptMatrix[i][j].x = vert[k].x
                            cptMatrix[i][j].y = vert[k].y
                            cptMatrix[i][j].z = vert[k].z

                    _rpPatchRefineQuadVector( vertex, stride, cptMatrix, res )

                    vertex += len(RwV3d)

                    # Set up normals
                    if meshFlags & rpPATCHMESHNORMALS:
                        if nrm != None:
                            for i in range(0, 4):
                                for j in range(0, 4):
                                    k = cptIdx[(j << 2) + i]
                                    cptMatrix[i][j].x = nrm[k].x
                                    cptMatrix[i][j].y = nrm[k].y
                                    cptMatrix[i][j].z = nrm[k].z

                            _rpPatchRefineQuadVector( vertex, stride, cptMatrix, res )

                        vertex += len(RwV3d)

                    # Set up the prelit.
                    if meshFlags & rpPATCHMESHPRELIGHTS:
                        if preLit != None:
                            for i in range(0, 4):
                                for j in range(0, 4):
                                    k = cptIdx[(j << 2) + i]
                                    cptMatrix[i][j].z = preLit[k].red
                                    cptMatrix[i][j].y = preLit[k].green
                                    cptMatrix[i][j].x = preLit[k].blue
                                    cptMatrix[i][j].w = preLit[k].alpha

                            _rpPatchRefineQuadColor( vertex, stride, cptMatrix, res )

                        vertex += len(RwRGBA)

                    # Set up the texccords.
                    for i in range(0, numTextureCoords and i < numTextureCoordsPatch):
                        texCoords = geom.texCoords[i]

                        cptTexCoords[0] = texCoords[cptIdx[0]]
                        cptTexCoords[1] = texCoords[cptIdx[3]]
                        cptTexCoords[2] = texCoords[cptIdx[12]]
                        cptTexCoords[3] = texCoords[cptIdx[15]]

                        _rpPatchRefineQuadTexCoords( vertex, stride, cptTexCoords, res )

                        vertex += len(RwTexCoords)

                    _rpPatchGenerateQuadIndex(idx, base, res)

                    base += numQuadVerts
                    pt += numQuadVerts * stride
                    idx += numQuadIndices
                    instMesh.numVerts += numQuadVerts
                    instMesh.numIndices += numQuadIndices
                    minVert += numQuadVerts
                    firstpatch = 0

                numCtrlIndices -= rpPATCHNUMCONTROLINDICES
                cptIdx += rpPATCHNUMCONTROLINDICES

            instMesh += 1
        else:
            numMeshResult -= 1

        mesh += 1
        numMesh -= 1

    instAtomic.numMeshes = numMeshResult

    RWRETURN(True)

#
# _rwD3D8PatchAtomicAllInOneNodeNode
#
# _refineNode
#
# Inputs :
# Outputs :
RwBool
_rwD3D8PatchAtomicAllInOneNodeNode( RxPipelineNodeInstance *self, const RxPipelineNodeParam *params )
    patchData: "RpNodePatchData" = None

    atomic: "RpAtomic" = None
    geom: "RpGeometry" = None
    geomFlags: "RwUInt32" = None

    atomicData: "PatchAtomicData" = None
    meshHeader: "RpMeshHeader" = None
    res: "RwInt32" = None
    numMeshes: "RwInt32" = None

    repEntry: "RwResEntry" = None
    repEntryOwner: "RwResEntry" = None

    patchMesh: "PatchMesh" = None
    numQuadPatches: "RwUInt32" = None
    numTriPatches: "RwUInt32" = None
    numVerts: "RwUInt32" = None

    owner: "void" = None

    resEntryHeader: "RxD3D8ResEntryHeader" = None

    matrix: "RwMatrix" = None
    lighting: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rwD3D8PatchAtomicAllInOneNodeNode"))

    RWASSERT(None != self)
    RWASSERT(None != params)

    patchData = self.privateData
    RWASSERT(None != patchData)

    # Cheap early out if this node's toggled off
    if 0 and (patchData.patchOn == False):
        RxPacketDispatch(None, PATCHPASSTHROUGH, self)
        RWRETURN(True)

    atomic = RxPipelineNodeParamGetData(params)
    RWASSERT(None != atomic)

    atomicData = PATCHATOMICGETDATA(atomic)
    RWASSERT(None != atomicData)

    geom = RpAtomicGetGeometry(atomic)
    RWASSERT(None != geom)

    geomFlags = RpGeometryGetFlags(geom)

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

    # Get the patch mesh. info
    patchMesh = atomicData.patchMesh
    RWASSERT(None != patchMesh)

    numQuadPatches = _rpPatchMeshGetNumQuadPatches(patchMesh)
    numTriPatches = _rpPatchMeshGetNumTriPatches(patchMesh)

    # Query for the LOD.
    res = (atomicData.lod.callback)(atomic, atomicData.lod.userData)

    # Total number of verts.
    numVerts = (numQuadPatches * PATCHQUADNUMVERT(res + 1)) +
    (numTriPatches * PATCHTRINUMVERT(res + 1))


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

    if None != repEntry:
        # If anything has changed, we should re-instance
        resEntryHeader = (repEntry + 1)

        if (resEntryHeader.serialNumber != meshHeader.serialNum) or (numVerts != _rwD3D8PatchGetNumTotalVertices(repEntry)):
            # Things have changed, destroy resources to force reinstance
            RwResourcesFreeResEntry(repEntry)
            repEntry = None

    # We need to re-generate the mesh due to some changes.
    if repEntry == None:
        numIndices: "RwInt32" = None
        size: "RwUInt32" = None
        fvf: "RwUInt32" = None
        stride: "RwUInt32" = None
        instAtomic: "RpPatchInstanceAtomic" = None
        instMesh: "RpPatchInstanceMesh" = None
        instancedData: "RxD3D8InstanceData" = None
        vertexBuffer: "LPDIRECT3DVERTEXBUFFER8" = None
        baseIndex: "RwUInt32" = None

        # Total number of indices and tris.
        numIndices = (numQuadPatches * PATCHQUADNUMINDEX(res + 1)) +
        (numTriPatches * PATCHTRINUMINDEX(res + 1))

        # Add extra indices for connecting patches together.
        numIndices += (numQuadPatches + numTriPatches - 1) * 2

        # Add extra for odd number of tri patches to preserve winding order.
        if res & 0x01:
            numIndices += (numTriPatches)

        # Create temporary atomic info (creates extra space for extra meshes)
        numMeshes *= 1 + (numIndices / 65535)

        size = len(RpPatchInstanceAtomic) +
        #
        # (numVerts * stride) +
        (numMeshes * len(RpPatchInstanceMesh)) +
        (numIndices * len(RxVertexIndex))

        instAtomic = RwMalloc(size, rwID_PATCHPLUGIN | rwMEMHINTDUR_FUNCTION)

        instAtomic.indices = (RxVertexIndex *) & instAtomic.meshes[numMeshes]
        instAtomic.numMeshes = numMeshes
        instAtomic.totalIndices = numIndices
        instAtomic.totalVerts = numVerts
        instAtomic.meshFlags = (_rpPatchMeshGetFlags(patchMesh))

        # Calculate vertex stride and the fvf
        fvf = D3DFVF_XYZ

        stride = len(RwV3d)

        if instAtomic.meshFlags & rpPATCHMESHNORMALS:
            fvf |= D3DFVF_NORMAL

            stride += len(RwV3d)

        if instAtomic.meshFlags & rpPATCHMESHPRELIGHTS:
            fvf |= D3DFVF_DIFFUSE

            stride += len(RwRGBA)

        # Texture coordinates
        match _rpPatchMeshFlagGetNumTexCoords(instAtomic.meshFlags):
            case 1:
                stride += 1 * len(RwTexCoords)
            fvf |= D3DFVF_TEX1
            break
            case 2:
                stride += 2 * len(RwTexCoords)
            fvf |= D3DFVF_TEX2
            break
            case 3:
                stride += 3 * len(RwTexCoords)
            fvf |= D3DFVF_TEX3
            break
            case 4:
                stride += 4 * len(RwTexCoords)
            fvf |= D3DFVF_TEX4
            break
            case 5:
                stride += 5 * len(RwTexCoords)
            fvf |= D3DFVF_TEX5
            break
            case 6:
                stride += 6 * len(RwTexCoords)
            fvf |= D3DFVF_TEX6
            break
            case 7:
                stride += 7 * len(RwTexCoords)
            fvf |= D3DFVF_TEX7
            break
            case 8:
                stride += 8 * len(RwTexCoords)
            fvf |= D3DFVF_TEX8
            break

        instAtomic.stride = stride

        # Create only one vertex buffer stored in the first instance data
        if False == _rxD3D8VertexBufferManagerCreate(fvf, numVerts * stride, (void **)&vertexBuffer, baseIndex):
            RwFree(instAtomic)

            RWRETURN(False)

        #
        # Tesselate the patch directly over the vertex buffer
        if SUCCEEDED(IDirect3DVertexBuffer8_Lock(vertexBuffer, baseIndex * stride, numVerts * stride, (RwUInt8 **)&(instAtomic.vertices), 0)):
            # Interpolate
            if False == _rpD3D8PatchInstanceAtomic(instAtomic, geom, res):
                _rxD3D8VertexBufferManagerDestroy(fvf, numVerts * stride, vertexBuffer, baseIndex)

                RwFree(instAtomic)

                RWRETURN(False)

            IDirect3DVertexBuffer8_Unlock(vertexBuffer)

        # update numMeshes, changed inside _rpD3D8PatchInstanceAtomic
        numMeshes = instAtomic.numMeshes

        # RxD3D8ResEntryHeader, stores serialNumber & numMeshes
        size = len(RxD3D8ResEntryHeader)

        # RxD3D8InstanceData structures, one for each mesh
        size += len(RxD3D8InstanceData) * numMeshes

        repEntry = RwResourcesAllocateResEntry(owner, repEntryOwner, size, _rwD3D8PatchDestroyVertexBuffer)
        RWASSERT(None != repEntry)

        # Blank the RpPatchInstanceAtomic & RxD3D8InstanceData's to '0'
        memset((repEntry + 1), 0, size)

        # Set the header info
        resEntryHeader = (repEntry + 1)
        resEntryHeader.serialNumber = meshHeader.serialNum
        resEntryHeader.numMeshes = numMeshes

        # Get the first RxD3D8InstanceData pointer
        instancedData = (resEntryHeader + 1)

        # Fill instance data and indices
        instMesh = instAtomic.meshes
        while numMeshes -= 1:
            #
            # Min vertex index,
            # (needed for instancing & reinstancing)
            instancedData.minVert = instMesh.minVert

            # Number of vertices
            instancedData.numVertices = instMesh.numVerts

            # Primitive type
            instancedData.primType = D3DPT_TRIANGLESTRIP

            # The number of indices
            instancedData.numIndices = instMesh.numIndices

            # Material
            instancedData.material = instMesh.material

            # Vertex shader
            instancedData.vertexShader = fvf

            # The vertex format stride
            instancedData.stride = stride

            # Initialize the vertex buffers pointers
            instancedData.vertexBuffer = vertexBuffer

            # Initialize vertex buffer managed to FALSE
            instancedData.baseIndex = baseIndex + instancedData.minVert

            instancedData.managed = True

            # Initialize vertex alpha
            if instAtomic.meshFlags & rpPATCHMESHPRELIGHTS and geom.preLitLum != None:
                mesh: "RpMesh" = None
                alpha: "RwInt32" = None
                indices: "RxVertexIndex" = None
                numIndices: "RwInt32" = None

                alpha = 0xff

                mesh = instMesh.mesh
                indices = mesh.indices
                numIndices = mesh.numIndices
                while numIndices -= 1:
                    alpha &= geom.preLitLum[*indices].alpha

                    indices += 1

                instancedData.vertexAlpha = (alpha != 0xff)
            else:
                instancedData.vertexAlpha = False

            #
            # Set the index buffer

            # Initialize the index buffers pointers
            instancedData.indexBuffer = None

            if _rpPatchGlobals.platform.use32bitsIndexBuffers and (instancedData.baseIndex + instancedData.numVertices) > 65535:
                if _rwD3D8IndexBuffer32bitsCreate( instancedData.numIndices, &(instancedData.indexBuffer)):
                    indexBuffer: "RwUInt32" = None

                    if D3D_OK == IDirect3DIndexBuffer8_Lock(instancedData.indexBuffer, 0, 0, (RwUInt8 **)&indexBuffer, 0):
                        i: "RwInt32" = None

                        for i in range(0, instancedData.numIndices):
                            indexBuffer[i] = instMesh.indices[i]

                        IDirect3DIndexBuffer8_Unlock(instancedData.indexBuffer)
                else:
                    instancedData.indexBuffer = None

            if instancedData.indexBuffer == None:
                if RwD3D8IndexBufferCreate(instancedData.numIndices, &(instancedData.indexBuffer)):
                    indexBuffer: "RxVertexIndex" = None

                    if D3D_OK == IDirect3DIndexBuffer8_Lock(instancedData.indexBuffer, 0, 0, (RwUInt8 **)&indexBuffer, 0):
                        memcpy(indexBuffer, instMesh.indices, len(RxVertexIndex) * instancedData.numIndices)

                        IDirect3DIndexBuffer8_Unlock(instancedData.indexBuffer)

            instancedData += 1
            instMesh += 1

        RwFree(instAtomic)

        geom.lockedSinceLastInst = 0
    else:
        if geom.lockedSinceLastInst & (rpGEOMETRYLOCKVERTICES | rpGEOMETRYLOCKNORMALS):
            numIndices: "RwInt32" = None
            size: "RwUInt32" = None
            instAtomic: "RpPatchInstanceAtomic" = None
            instancedData: "RxD3D8InstanceData" = None

            # Set the header info
            resEntryHeader = (repEntry + 1)

            # Get the first RxD3D8InstanceData pointer
            instancedData = (resEntryHeader + 1)

            # Total number of indices and tris.
            numIndices = (numQuadPatches * PATCHQUADNUMINDEX(res + 1)) +
            (numTriPatches * PATCHTRINUMINDEX(res + 1))

            # Add extra indices for connecting patches together.
            numIndices += (numQuadPatches + numTriPatches - 1) * 2

            # Add extra for odd number of tri patches to preserve winding order.
            if res & 0x01:
                numIndices += (numTriPatches)

            # Create temporary atomic info
            size = len(RpPatchInstanceAtomic) +
            (numMeshes * len(RpPatchInstanceMesh))

            instAtomic = RwMalloc(size, rwID_PATCHPLUGIN | rwMEMHINTDUR_FUNCTION)

            instAtomic.indices = None
            instAtomic.numMeshes = numMeshes
            instAtomic.totalIndices = numIndices
            instAtomic.totalVerts = numVerts
            instAtomic.meshFlags = (_rpPatchMeshGetFlags(patchMesh))
            instAtomic.stride = instancedData.stride

            #
            # Tesselate the patch directly over the vertex buffer
            if SUCCEEDED(IDirect3DVertexBuffer8_Lock(instancedData.vertexBuffer, (instancedData.baseIndex - instancedData.minVert) * instancedData.stride, numVerts * instancedData.stride, (RwUInt8 **)&(instAtomic.vertices), 0)):
                # Interpolate
                if False == _rpPatchReInstanceAtomic(instAtomic, geom, res):
                    IDirect3DVertexBuffer8_Unlock(instancedData.vertexBuffer)

                    RwFree(instAtomic)

                    RWRETURN(False)

                IDirect3DVertexBuffer8_Unlock(instancedData.vertexBuffer)

            RwFree(instAtomic)

            geom.lockedSinceLastInst = 0

        RwResourcesUseResEntry(repEntry)

    #
    # Set up lights
    _rwD3D8AtomicDefaultLightingCallback(atomic)

    #
    # Set the world transform
    matrix = RwFrameGetLTM(RpAtomicGetFrame(atomic))

    RwD3D8SetTransformWorld(matrix)

    RwD3D8GetRenderState(D3DRS_LIGHTING, lighting)

    if lighting:
        if ((RwD3D8GetCaps()).DevCaps & D3DDEVCAPS_HWTRANSFORMANDLIGHT) != 0:
            RwD3D8SetRenderState(D3DRS_NORMALIZENORMALS, True)
        elif not rwMatrixTestFlags(matrix, (rwMATRIXTYPENORMAL | rwMATRIXINTERNALIDENTITY)):
            minlimit = 0.9
            maxlimit = 1.1
            length: "RwReal" = None

            length = RwV3dDotProduct(&(matrix.right), &(matrix.right))

            if (FLOATASINT(length) > FLOATASINT(maxlimit)) or (FLOATASINT(length) < FLOATASINT(minlimit)):
                RwD3D8SetRenderState(D3DRS_NORMALIZENORMALS, True)
            else:
                length = RwV3dDotProduct(&(matrix.up), &(matrix.up))

                if (FLOATASINT(length) > FLOATASINT(maxlimit)) or (FLOATASINT(length) < FLOATASINT(minlimit)):
                    RwD3D8SetRenderState(D3DRS_NORMALIZENORMALS, True)
                else:
                    length = RwV3dDotProduct(&(matrix.at), &(matrix.at))

                    if (FLOATASINT(length) > FLOATASINT(maxlimit)) or (FLOATASINT(length) < FLOATASINT(minlimit)):
                        RwD3D8SetRenderState(D3DRS_NORMALIZENORMALS, True)
                    else:
                        RwD3D8SetRenderState(D3DRS_NORMALIZENORMALS, False)
        else:
            RwD3D8SetRenderState(D3DRS_NORMALIZENORMALS, False)
    else:
        RwD3D8SetRenderState(D3DRS_NORMALIZENORMALS, False)

    #
    # Render
    if patchData.renderCallback != None:
        patchData.renderCallback(repEntry, atomic, rpATOMIC, geomFlags)

    # #ifdef RWMETRICS  (preprocessor? i barely know her)
    # Now update our metrics statistics
    RWSRCGLOBAL(metrics).numVertices += numVerts
    RWSRCGLOBAL(metrics).numTriangles += (numQuadPatches * PATCHQUADNUMTRI(res + 1)) +
    (numTriPatches * PATCHTRINUMTRI(res + 1))
    # #endif

    RWRETURN(True)

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
