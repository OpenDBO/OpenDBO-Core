# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskin/d3d9/noded3d9patchskinatomicinstance.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatchskin/d3d9/noded3d9patchskinatomicinstance.c` (1026 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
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
from rpskin import *  # noqa: F403 (it is fine)

from patch import *  # noqa: F403 (it is fine)
from patchatomic import *  # noqa: F403 (it is fine)
from patchmesh import *  # noqa: F403 (it is fine)

from noded3d9patchatomicinstance import *  # noqa: F403 (it is fine)
from noded3d9patchskinatomicinstance import *  # noqa: F403 (it is fine)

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
# _rpD3D9PatchAtomicInstance
# _refineNode
# Inputs :
# Outputs :
static RwResEntry *
_rpD3D9PatchSkinAtomicInstance(PatchMesh *patchMesh, RpAtomic *atomic, RpGeometry *geom, RwInt32 res)
    numQuadPatches: "RwUInt32" = None
    numTriPatches: "RwUInt32" = None
    RwUInt32 numVerts, numIndices, numMeshes
    meshHeader: "RpMeshHeader" = None
    skin: "RpSkin" = None
    hierarchy: "RpHAnimHierarchy" = None
    declaration = [None] * 18  # was D3DVERTEXELEMENT9[18]
    instancedData: "RxD3D9InstanceData" = None
    vertexStream: "RxD3D9VertexStream" = None
    declarationIndex: "RwUInt32" = None
    numTextureCoords: "RwUInt32" = None
    vertexDeclaration: "void" = None
    RwUInt32 n, size
    instAtomic: "RpPatchInstanceAtomic" = None
    instMesh: "RpPatchInstanceMesh" = None
    repEntry: "RwResEntry" = None
    resEntryHeader: "RxD3D9ResEntryHeader" = None
    startIndex: "RwUInt32" = None
    indexBuffer: "RxVertexIndex" = None
    indexBuffer32: "RwUInt32" = None
    repEntryOwner: "RwResEntry" = None
    owner: "void" = None

    RWFUNCTION(RWSTRING("_rpD3D9PatchAtomicInstance"))

    numQuadPatches = _rpPatchMeshGetNumQuadPatches(patchMesh)
    numTriPatches = _rpPatchMeshGetNumTriPatches(patchMesh)

    # Total number of verts.
    numVerts = (numQuadPatches * PATCHQUADNUMVERT(res + 1)) +
    (numTriPatches * PATCHTRINUMVERT(res + 1))

    # Total number of indices and tris.
    numIndices = (numQuadPatches * PATCHQUADNUMINDEX(res + 1)) +
    (numTriPatches * PATCHTRINUMINDEX(res + 1))

    # Add extra indices for connecting patches together.
    numIndices += (numQuadPatches + numTriPatches - 1) * 2

    # Add extra for odd number of tri patches to preserve winding order.
    if res & 0x01:
        numIndices += (numTriPatches)

    # Get skin info
    skin = RpSkinGeometryGetSkin(geom)

    # Get hierarchy
    if skin != None:
        # get hierarchy info
        hierarchy = RpSkinAtomicGetHAnimHierarchy(atomic)
    else:
        hierarchy = None

    # Create temporary atomic info (creates extra space for extra meshes)
    meshHeader = geom.mesh
    numMeshes = meshHeader.numMeshes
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

    #
    # Create vertex declaration
    declarationIndex = 0

    # Positions
    declaration[declarationIndex].Stream = 0
    declaration[declarationIndex].Offset = 0
    declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
    declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
    declaration[declarationIndex].Usage = D3DDECLUSAGE_POSITION
    declaration[declarationIndex].UsageIndex = 0
    declarationIndex += 1
    vertexStream.stride = len(RwV3d)
    vertexStream.geometryFlags = rpGEOMETRYLOCKVERTICES

    if instAtomic.meshFlags & rpPATCHMESHNORMALS:
        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = vertexStream.stride
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_NORMAL
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        vertexStream.stride += len(RwV3d)
        vertexStream.geometryFlags |= rpGEOMETRYLOCKNORMALS

    if instAtomic.meshFlags & rpPATCHMESHPRELIGHTS:
        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = vertexStream.stride
        declaration[declarationIndex].Type = D3DDECLTYPE_D3DCOLOR
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_COLOR
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        vertexStream.stride += len(RwRGBA)
        vertexStream.geometryFlags |= rpGEOMETRYLOCKPRELIGHT

    # Texture coordinates
    numTextureCoords = _rpPatchMeshFlagGetNumTexCoords(instAtomic.meshFlags)
    for n in range(0, numTextureCoords):
        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = vertexStream.stride
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT2
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_TEXCOORD
        declaration[declarationIndex].UsageIndex = n
        declarationIndex += 1
        vertexStream.stride += len(RwV2d)
        vertexStream.geometryFlags |= (rpGEOMETRYLOCKTEXCOORDS1 << n)

    declaration[declarationIndex].Stream = 0xFF
    declaration[declarationIndex].Offset = 0
    declaration[declarationIndex].Type = D3DDECLTYPE_UNUSED
    declaration[declarationIndex].Method = 0
    declaration[declarationIndex].Usage = 0
    declaration[declarationIndex].UsageIndex = 0

    RwD3D9CreateVertexDeclaration(declaration, vertexDeclaration)

    # Create only one vertex buffer stored in the first instance data
    vertexStream.managed = True
    vertexStream.dynamicLock = False

    if False == RwD3D9CreateVertexBuffer(vertexStream.stride, numVerts * (vertexStream.stride), &(vertexStream.vertexBuffer), &(vertexStream.offset)):
        RwFree(instAtomic)

        RWRETURN(None)

    instAtomic.stride = vertexStream.stride

    #
    # Tesselate the patch directly over the vertex buffer
    if hierarchy != None:
        vertices: "RwUInt8" = None
        normals: "RwUInt8" = None
        RpMorphTarget * const morphTarget = geom.morphTarget[0]
        RwV3d * const originalVertices = morphTarget.verts
        RwV3d * const originalNormals = morphTarget.normals

        matrixArray: "RwMatrix" = None

        # allocate space for skined vertices
        vertices = RwMalloc(2 * (geom.numVertices) * len(RwV3d), rwID_PATCHPLUGIN | rwMEMHINTDUR_FUNCTION)
        normals = vertices + (geom.numVertices) * len(RwV3d)

        # Vertex blending
        # Perform matrix blending
        matrixArray = _rwD3D9SkinPrepareMatrix(atomic, skin, hierarchy)

        # #if defined(NOASM)  (preprocessor? i barely know her)
        _rpSkinGenericMatrixBlend(geom.numVertices, RpSkinGetVertexBoneWeights(skin), RpSkinGetVertexBoneIndices(skin), matrixArray, vertices, originalVertices, normals, originalNormals, len(RwV3d))

        # #else
        # #if !defined(NOSSEASM)
        if _rwIntelSSEsupported():
            _rpSkinIntelSSEMatrixBlend(geom.numVertices, RpSkinGetVertexBoneWeights(skin), RpSkinGetVertexBoneIndices(skin), matrixArray, vertices, originalVertices, normals, originalNormals, len(RwV3d))
        else:
            pass  # TODO(snake): port the rest of this
            # #endif /* !defined(NOSSEASM) */

        if True:  # scoped block (python does not have those, so here is an if)
            _rpSkinIntelx86MatrixBlend(geom.numVertices, RpSkinGetVertexBoneWeights(skin), RpSkinGetVertexBoneIndices(skin), matrixArray, vertices, originalVertices, normals, originalNormals, len(RwV3d))

        # #endif /* defined(NOASM) */

        # Nasty change to cheat the tesselation function
        morphTarget.verts = vertices
        morphTarget.normals = normals

        #
        # Tesselate the patch directly over the vertex buffer
        if SUCCEEDED(IDirect3DVertexBuffer9_Lock(vertexStream.vertexBuffer, vertexStream.offset, numVerts * (vertexStream.stride), (RwUInt8 **)&(instAtomic.vertices), 0)):
            if False == _rpD3D9PatchInstanceAtomic(instAtomic, geom, res):
                # Free temp skined info
                RwFree(vertices)

                RwD3D9DestroyVertexBuffer(vertexStream.stride, (vertexStream.stride) * numVerts, vertexStream.vertexBuffer, vertexStream.offset)

                RwFree(instAtomic)

                RWRETURN(None)

            IDirect3DVertexBuffer9_Unlock(vertexStream.vertexBuffer)

        # restore geom variables
        morphTarget.verts = originalVertices
        morphTarget.normals = originalNormals

        # Free temp skined info
        RwFree(vertices)
    else:
        if SUCCEEDED(IDirect3DVertexBuffer9_Lock(vertexStream.vertexBuffer, vertexStream.offset, numVerts * (vertexStream.stride), (RwUInt8 **)&(instAtomic.vertices), 0)):
            # Interpolate
            if False == _rpD3D9PatchInstanceAtomic(instAtomic, geom, res):
                RwD3D9DestroyVertexBuffer(vertexStream.stride, (vertexStream.stride) * numVerts, vertexStream.vertexBuffer, vertexStream.offset)

                RwFree(instAtomic)

                RWRETURN(None)

            IDirect3DVertexBuffer9_Unlock(vertexStream.vertexBuffer)

    # update numMeshes, changed inside _rpD3D9PatchInstanceAtomic
    numMeshes = instAtomic.numMeshes

    # RxD3D9ResEntryHeader, stores serialNumber & numMeshes
    size = len(RxD3D9ResEntryHeader)

    # RxD3D9InstanceData structures, one for each mesh
    size += len(RxD3D9InstanceData) * numMeshes

    # If the geometry has more than one morph target the resEntry in the
    # atomic is used else the resEntry in the geometry
    if RpGeometryGetNumMorphTargets(geom) != 1:
        owner = atomic
        repEntryOwner = atomic.repEntry
    else:
        owner = geom
        repEntryOwner = geom.repEntry

    repEntry = RwResourcesAllocateResEntry(owner, repEntryOwner, size, _rwD3D9ResourceEntryInstanceDataDestroy)
    RWASSERT(None != repEntry)

    # Blank the RpPatchInstanceAtomic & RxD3D9InstanceData's to '0'
    memset((repEntry + 1), 0, size)

    # Set the header info
    resEntryHeader = (repEntry + 1)
    resEntryHeader.serialNumber = meshHeader.serialNum
    resEntryHeader.numMeshes = numMeshes
    resEntryHeader.totalNumVertex = numVerts

    #
    # Create the index buffer if needed
    indexBuffer = None
    indexBuffer32 = None

    resEntryHeader.indexBuffer = None
    resEntryHeader.totalNumIndex = 0

    if (meshHeader.flags & rpMESHHEADERUNINDEXED) == 0:
        # Calculate total num indices
        instMesh = instAtomic.meshes
        while numMeshes -= 1:
            resEntryHeader.totalNumIndex += instMesh.numIndices

            instMesh += 1

        numMeshes = resEntryHeader.numMeshes

        # Initialize the index buffers pointers
        if resEntryHeader.totalNumIndex:
            if _rpPatchGlobals.platform.use32bitsIndexBuffers and numVerts > 65535:
                if _rwD3D9IndexBuffer32bitsCreate( resEntryHeader.totalNumIndex, &(resEntryHeader.indexBuffer)):
                    IDirect3DIndexBuffer9_Lock(resEntryHeader.indexBuffer, 0, 0, (RwUInt8 **)&indexBuffer32, 0)

            if indexBuffer32 == None:
                if RwD3D9IndexBufferCreate(resEntryHeader.totalNumIndex, &(resEntryHeader.indexBuffer)):
                    IDirect3DIndexBuffer9_Lock(resEntryHeader.indexBuffer, 0, 0, (RwUInt8 **)&indexBuffer, 0)

    # Primitive type
    resEntryHeader.primType = D3DPT_TRIANGLESTRIP

    # Initialize the vertex buffers pointers
    resEntryHeader.useOffsets = False

    resEntryHeader.vertexStream[0].vertexBuffer = vertexStream.vertexBuffer
    resEntryHeader.vertexStream[0].offset = vertexStream.offset
    resEntryHeader.vertexStream[0].stride = vertexStream.stride
    resEntryHeader.vertexStream[0].geometryFlags = vertexStream.geometryFlags
    resEntryHeader.vertexStream[0].managed = vertexStream.managed
    resEntryHeader.vertexStream[0].dynamicLock = vertexStream.dynamicLock

    for n in range(1, RWD3D9_MAX_VERTEX_STREAMS):
        resEntryHeader.vertexStream[n].vertexBuffer = None
        resEntryHeader.vertexStream[n].offset = 0
        resEntryHeader.vertexStream[n].stride = 0
        resEntryHeader.vertexStream[n].geometryFlags = False
        resEntryHeader.vertexStream[n].managed = False
        resEntryHeader.vertexStream[n].dynamicLock = False

    # Vertex declaration
    resEntryHeader.vertexDeclaration = vertexDeclaration

    # Get the first RxD3D9InstanceData pointer
    instancedData = (resEntryHeader + 1)

    # Fill instance data and indices
    startIndex = 0

    instMesh = instAtomic.meshes
    while numMeshes -= 1:
        #
        # Min vertex index,
        # (needed for instancing & reinstancing)
        instancedData.minVert = instMesh.minVert

        # Number of vertices
        instancedData.numVertices = instMesh.numVerts

        # The number of primitives
        RWASSERT(instMesh.numIndices > 2)
        instancedData.numPrimitives = instMesh.numIndices - 2

        # Material
        instancedData.material = instMesh.material

        # Vertex shader
        instancedData.vertexShader = None

        # Initialize base index
        instancedData.baseIndex = ((vertexStream.offset) / (vertexStream.stride)) + instancedData.minVert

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
        # copy indices if needed
        if indexBuffer != None or indexBuffer32 != None:
            instancedData.numIndex = instMesh.numIndices
            instancedData.startIndex = startIndex

            if indexBuffer32 != None:
                i: "RwUInt32" = None

                for i in range(0, instMesh.numIndices):
                    *indexBuffer32 += 1 = instMesh.indices[i]
            else:
                memcpy(indexBuffer, instMesh.indices, len(RxVertexIndex) * (instMesh.numIndices))

                indexBuffer += instMesh.numIndices

            startIndex += instMesh.numIndices
        else:
            instancedData.numIndex = 0
            instancedData.startIndex = 0

        instancedData += 1
        instMesh += 1

    if indexBuffer != None or indexBuffer32 != None:
        IDirect3DIndexBuffer9_Unlock(resEntryHeader.indexBuffer)

    RwFree(instAtomic)

    geom.lockedSinceLastInst = 0

    RWRETURN(repEntry)

#
# _rwD3D9PatchSkinAtomicAllInOneNodeNode
#
# _refineNode
#
# Inputs :
# Outputs :
RwBool
_rwD3D9PatchSkinAtomicAllInOneNodeNode( RxPipelineNodeInstance *self, const RxPipelineNodeParam *params )
    patchData: "RpNodePatchData" = None

    atomic: "RpAtomic" = None
    geom: "RpGeometry" = None
    geomFlags: "RwUInt32" = None

    skin: "RpSkin" = None

    atomicData: "PatchAtomicData" = None
    meshHeader: "RpMeshHeader" = None
    res: "RwInt32" = None
    numMeshes: "RwInt32" = None

    repEntry: "RwResEntry" = None

    patchMesh: "PatchMesh" = None
    numQuadPatches: "RwUInt32" = None
    numTriPatches: "RwUInt32" = None
    numVerts: "RwUInt32" = None

    matrix: "RwMatrix" = None
    lighting: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rwD3D9PatchSkinAtomicAllInOneNodeNode"))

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
        repEntry = atomic.repEntry
    else:
        repEntry = geom.repEntry

    if None != repEntry:
        resEntryHeader: "RxD3D9ResEntryHeader" = None

        # If anything has changed, we should re-instance
        resEntryHeader = (repEntry + 1)

        if (resEntryHeader.serialNumber != meshHeader.serialNum) or (numVerts != resEntryHeader.totalNumVertex):
            # Things have changed, destroy resources to force reinstance
            RwResourcesFreeResEntry(repEntry)
            repEntry = None

    # Get skin info
    skin = RpSkinGeometryGetSkin(geom)

    # We need to re-generate the mesh due to some changes.
    if repEntry == None:
        repEntry = _rpD3D9PatchSkinAtomicInstance(patchMesh, atomic, geom, res)
        if repEntry == None:
            RWRETURN(False)
    else:
        if skin != None or (geom.lockedSinceLastInst & (rpGEOMETRYLOCKVERTICES | rpGEOMETRYLOCKNORMALS)) != 0:
            numIndices: "RwInt32" = None
            size: "RwUInt32" = None
            meshFlags: "RpPatchMeshFlag" = None
            instAtomic: "RpPatchInstanceAtomic" = None
            resEntryHeader: "RxD3D9ResEntryHeader" = None
            vertexStream: "RxD3D9VertexStream" = None
            hierarchy: "RpHAnimHierarchy" = None

            resEntryHeader = (repEntry + 1)

            # I assume positions and normals are on the first stream
            vertexStream = &(resEntryHeader.vertexStream[0])

            # Calculate vertex stride and the fvf
            meshFlags = (_rpPatchMeshGetFlags(patchMesh))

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
            instAtomic.meshFlags = meshFlags
            instAtomic.stride = vertexStream.stride

            # Check skin
            if skin != None:
                # get hierarchy info
                hierarchy = RpSkinAtomicGetHAnimHierarchy(atomic)
            else:
                hierarchy = None

            if hierarchy != None:
                vertices: "RwUInt8" = None
                normals: "RwUInt8" = None
                RpMorphTarget * const morphTarget = geom.morphTarget[0]
                RwV3d * const originalVertices = morphTarget.verts
                RwV3d * const originalNormals = morphTarget.normals

                matrixArray: "RwMatrix" = None

                # allocate space for skined vertices
                vertices = RwMalloc(2 * (geom.numVertices) * len(RwV3d), rwID_PATCHPLUGIN | rwMEMHINTDUR_FUNCTION)
                normals = vertices + (geom.numVertices) * len(RwV3d)


                # Vertex blending
                # Perform matrix blending
                matrixArray = _rwD3D9SkinPrepareMatrix(atomic, skin, hierarchy)

                # #if defined(NOASM)
                _rpSkinGenericMatrixBlend(geom.numVertices, RpSkinGetVertexBoneWeights(skin), RpSkinGetVertexBoneIndices(skin), matrixArray, vertices, originalVertices, normals, originalNormals, len(RwV3d))

                # #else

                # #if !defined(NOSSEASM)
                if _rwIntelSSEsupported():
                    _rpSkinIntelSSEMatrixBlend(geom.numVertices, RpSkinGetVertexBoneWeights(skin), RpSkinGetVertexBoneIndices(skin), matrixArray, vertices, originalVertices, normals, originalNormals, len(RwV3d))
                else:
                    pass  # TODO(snake): port the rest of this
                    # #endif /* !defined(NOSSEASM) */

                if True:  # scoped block (python does not have those, so here is an if)
                    _rpSkinIntelx86MatrixBlend(geom.numVertices, RpSkinGetVertexBoneWeights(skin), RpSkinGetVertexBoneIndices(skin), matrixArray, vertices, originalVertices, normals, originalNormals, len(RwV3d))

                # #endif /* defined(NOASM) */

                # Nasty change to cheat the tesselation function
                morphTarget.verts = vertices
                morphTarget.normals = normals

                #
                # Tesselate the patch directly over the vertex buffer
                if vertexStream.managed:
                    IDirect3DVertexBuffer9_Lock(vertexStream.vertexBuffer, vertexStream.offset, numVerts * (vertexStream.stride), (RwUInt8 **)&(instAtomic.vertices), 0)
                else:
                    if vertexStream.vertexBuffer != None and vertexStream.offset == 0 and vertexStream.dynamicLock == False:
                        IDirect3DVertexBuffer9_Lock(vertexStream.vertexBuffer, 0, 0, (RwUInt8 **)&(instAtomic.vertices), D3DLOCK_DISCARD)
                    else:
                        newOffset: "RwUInt32" = None

                        # Use Dynamic Lock
                        RwD3D9DynamicVertexBufferLock(vertexStream.stride, numVerts, (void **)&(vertexStream.vertexBuffer), (void **)&(instAtomic.vertices), newOffset)

                        newOffset = newOffset * (vertexStream.stride)

                        vertexStream.offset = newOffset

                        if resEntryHeader.useOffsets == False:
                            numMeshes: "RwUInt32" = None
                            instancedData: "RxD3D9InstanceData" = None

                            numMeshes = resEntryHeader.numMeshes
                            instancedData = (resEntryHeader + 1)

                            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                                instancedData.baseIndex = instancedData.minVert + (newOffset / (vertexStream.stride))

                                instancedData += 1
                            while numMeshes -= 1:
                                pass  # TODO(snake): port the rest of this

                    _rpPatchReInstanceAtomic(instAtomic, geom, res)

                IDirect3DVertexBuffer9_Unlock(vertexStream.vertexBuffer)

                # restore geom variables
                morphTarget.verts = originalVertices
                morphTarget.normals = originalNormals

                # Free temp skined info
                RwFree(vertices)
            else:
                #
                # Tesselate the patch directly over the vertex buffer
                if geom.lockedSinceLastInst & (rpGEOMETRYLOCKVERTICES | rpGEOMETRYLOCKNORMALS):
                    if vertexStream.managed:
                        IDirect3DVertexBuffer9_Lock(vertexStream.vertexBuffer, vertexStream.offset, numVerts * (vertexStream.stride), (RwUInt8 **)&(instAtomic.vertices), 0)
                    else:
                        IDirect3DVertexBuffer9_Lock(vertexStream.vertexBuffer, 0, 0, (RwUInt8 **)&(instAtomic.vertices), D3DLOCK_DISCARD)

                    _rpPatchReInstanceAtomic(instAtomic, geom, res)

                    IDirect3DVertexBuffer9_Unlock(vertexStream.vertexBuffer)

            RwFree(instAtomic)

            geom.lockedSinceLastInst = 0

        RwResourcesUseResEntry(repEntry)

    #
    # Set up lights
    _rwD3D9AtomicDefaultLightingCallback(atomic)

    #
    # Set the world transform
    matrix = RwFrameGetLTM(RpAtomicGetFrame(atomic))

    RwD3D9SetTransformWorld(matrix)

    RwD3D9GetRenderState(D3DRS_LIGHTING, lighting)

    if lighting:
        if _rpPatchGlobals.platform.hardwareTL:
            RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, True)
        elif not rwMatrixTestFlags(matrix, (rwMATRIXTYPENORMAL | rwMATRIXINTERNALIDENTITY)):
            minlimit = 0.9
            maxlimit = 1.1
            length: "RwReal" = None

            length = RwV3dDotProduct(&(matrix.right), &(matrix.right))

            if (FLOATASINT(length) > FLOATASINT(maxlimit)) or (FLOATASINT(length) < FLOATASINT(minlimit)):
                RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, True)
            else:
                length = RwV3dDotProduct(&(matrix.up), &(matrix.up))

                if (FLOATASINT(length) > FLOATASINT(maxlimit)) or (FLOATASINT(length) < FLOATASINT(minlimit)):
                    RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, True)
                else:
                    length = RwV3dDotProduct(&(matrix.at), &(matrix.at))

                    if (FLOATASINT(length) > FLOATASINT(maxlimit)) or (FLOATASINT(length) < FLOATASINT(minlimit)):
                        RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, True)
                    else:
                        RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, False)
        else:
            RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, False)
    else:
        RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, False)

    #
    # Render
    if patchData.renderCallback != None:
        patchData.renderCallback(repEntry, atomic, rpATOMIC, RpGeometryGetFlags(geom))

    # #ifdef RWMETRICS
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
