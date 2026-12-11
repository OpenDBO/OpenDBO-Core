# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskinmatfx/d3d8/noded3d8patchskinatomicinstance.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rppatchskinmatfx/d3d8/noded3d8patchskinatomicinstance.c` (720 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
This file is now 100% Pythonic, according to a guy we asked.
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

from noded3d8patchatomicinstance import *  # noqa: F403 (it is fine)
from noded3d8patchskinatomicinstance import *  # noqa: F403 (it is fine)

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
# _rwD3D8PatchSkinAtomicAllInOneNodeNode
#
# _refineNode
#
# Inputs :
# Outputs :
RwBool
_rwD3D8PatchSkinAtomicAllInOneNodeNode( RxPipelineNodeInstance *self, const RxPipelineNodeParam *params )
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
    repEntryOwner: "RwResEntry" = None

    patchMesh: "PatchMesh" = None
    numQuadPatches: "RwUInt32" = None
    numTriPatches: "RwUInt32" = None
    numVerts: "RwUInt32" = None

    owner: "void" = None

    resEntryHeader = None

    matrix: "RwMatrix" = None
    lighting: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rwD3D8PatchSkinAtomicAllInOneNodeNode"))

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

    # Get skin info
    skin = RpSkinGeometryGetSkin(geom)

    # We need to re-generate the mesh due to some changes.
    if repEntry == None or skin != None or (geom.lockedSinceLastInst & (rpGEOMETRYLOCKVERTICES | rpGEOMETRYLOCKNORMALS)) != 0:
        numIndices: "RwInt32" = None
        size: "RwUInt32" = None
        fvf: "RwUInt32" = None
        stride: "RwUInt32" = None
        meshFlags: "RpPatchMeshFlag" = None
        instAtomic: "RpPatchInstanceAtomic" = None
        instMesh: "RpPatchInstanceMesh" = None
        instancedData: "RxD3D8InstanceData" = None
        vertexBuffer: "LPDIRECT3DVERTEXBUFFER8" = None
        baseIndex: "RwUInt32" = None
        bReinstance: "RwBool" = None
        hierarchy: "RpHAnimHierarchy" = None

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

        if repEntry == None:
            fvf = D3DFVF_XYZ
            stride = len(RwV3d)

            if meshFlags & rpPATCHMESHNORMALS:
                fvf |= D3DFVF_NORMAL
                stride += len(RwV3d)

            if meshFlags & rpPATCHMESHPRELIGHTS:
                fvf |= D3DFVF_DIFFUSE
                stride += len(RwRGBA)

            # Texture coordinates
            match _rpPatchMeshFlagGetNumTexCoords(meshFlags):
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

            # Create only one vertex buffer stored in the first instance data
            if False == _rxD3D8VertexBufferManagerCreate(fvf, numVerts * stride, (void **)&vertexBuffer, baseIndex):
                RWRETURN(False)

            instancedData = None

            # Reserve extra space for added meshes
            numMeshes *= 1 + (numIndices / 65535)

            # Create temporary atomic info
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

            instAtomic.meshFlags = meshFlags
            instAtomic.stride = stride

            bReinstance = False
        else:
            # Get the first RxD3D8InstanceData pointer
            instancedData = (resEntryHeader + 1)

            fvf = instancedData.vertexShader
            stride = instancedData.stride

            vertexBuffer = (instancedData.vertexBuffer)
            baseIndex = (instancedData.baseIndex - instancedData.minVert)

            # Create temporary atomic info
            size = len(RpPatchInstanceAtomic) +
            (numMeshes * len(RpPatchInstanceMesh))

            instAtomic = RwMalloc(size, rwID_PATCHPLUGIN | rwMEMHINTDUR_FUNCTION)

            instAtomic.indices = None
            instAtomic.numMeshes = numMeshes
            instAtomic.totalIndices = numIndices
            instAtomic.totalVerts = numVerts

            instAtomic.meshFlags = meshFlags
            instAtomic.stride = stride

            bReinstance = True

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
            matrixArray = _rwD3D8SkinPrepareMatrix(atomic, skin, hierarchy)

            # #if defined(NOASM)  (preprocessor? i barely know her)
            _rpSkinGenericMatrixBlend(geom.numVertices, RpSkinGetVertexBoneWeights(skin), RpSkinGetVertexBoneIndices(skin), matrixArray, vertices, originalVertices, normals, originalNormals, len(RwV3d))

            # #else
            # #if !defined(NOSSEASM)
            if _rwIntelSSEsupported():
                _rpSkinIntelSSEMatrixBlend(geom.numVertices, RpSkinGetVertexBoneWeights(skin), RpSkinGetVertexBoneIndices(skin), matrixArray, vertices, originalVertices, normals, originalNormals, len(RwV3d))
            else:
                pass  # TODO(snake): port the rest of this
                # #endif
            if True:  # scoped block (python does not have those, so here is an if)
                _rpSkinIntelx86MatrixBlend(geom.numVertices, RpSkinGetVertexBoneWeights(skin), RpSkinGetVertexBoneIndices(skin), matrixArray, vertices, originalVertices, normals, originalNormals, len(RwV3d))
            # #endif

            # Nasty change to cheat the tesselation function
            morphTarget.verts = vertices
            morphTarget.normals = normals

            #
            # Tesselate the patch directly over the vertex buffer
            if SUCCEEDED(IDirect3DVertexBuffer8_Lock( vertexBuffer, baseIndex * stride, numVerts * stride, (RwUInt8 **)&(instAtomic.vertices), D3DLOCK_NOSYSLOCK)):
                if bReinstance:
                    _rpPatchReInstanceAtomic(instAtomic, geom, res)
                else:
                    _rpD3D8PatchInstanceAtomic(instAtomic, geom, res)

                IDirect3DVertexBuffer8_Unlock(vertexBuffer)

            # restore geom variables
            morphTarget.verts = originalVertices
            morphTarget.normals = originalNormals

            # Free temp skined info
            RwFree(vertices)
        else:
            #
            # Tesselate the patch directly over the vertex buffer
            if SUCCEEDED(IDirect3DVertexBuffer8_Lock( vertexBuffer, baseIndex * stride, numVerts * stride, (RwUInt8 **)&(instAtomic.vertices), D3DLOCK_NOSYSLOCK)):
                if bReinstance:
                    if geom.lockedSinceLastInst & (rpGEOMETRYLOCKVERTICES | rpGEOMETRYLOCKNORMALS):
                        _rpPatchReInstanceAtomic(instAtomic, geom, res)
                else:
                    _rpD3D8PatchInstanceAtomic(instAtomic, geom, res)

                IDirect3DVertexBuffer8_Unlock(vertexBuffer)

        # Fill instance data and indices
        if not bReinstance:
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
        else:
            RwResourcesUseResEntry(repEntry)

        RwFree(instAtomic)

        geom.lockedSinceLastInst = 0
    else:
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
        if _rpPatchGlobals.platform.hardwareTL:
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
