# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpteam/d3d8/teamskind3d8.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpteam/d3d8/teamskind3d8.c` (2407 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================

import d3d8  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpteam import *  # noqa: F403 (it is fine)

from teampipes import *  # noqa: F403 (it is fine)
from teamskin import *  # noqa: F403 (it is fine)
from team import *  # noqa: F403 (it is fine)

from ......rpskin2.d3d8.skind3d8 import *  # noqa: F403 (it is fine)
from ......rpskin2.skin import *  # noqa: F403 (it is fine)

from teamstaticd3d8 import *  # noqa: F403 (it is fine)

# Pre compiled vertex shader
from skindefs import *  # noqa: F403 (it is fine)
from skinshdr import *  # noqa: F403 (it is fine)
from dualskinshdr import *  # noqa: F403 (it is fine)
from envmapskinshdr import *  # noqa: F403 (it is fine)
from skinshdr_unlit import *  # noqa: F403 (it is fine)
from skinshdr_unlit_nofog import *  # noqa: F403 (it is fine)

NUMCLUSTERSOFINTEREST = 0
NUMOUTPUTS = 0

NUM_ROWS = 3

COLORSCALAR = 0.003921568627450980392156862745098 /* 1.0/ 255.0 */

#
#
#
# CUSTOM FAST SKIN
#
#

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
_rpTeamD3D8MatrixTransposed3Rows = struct _rpTeamD3D8MatrixTransposed3Rows
@dataclass  # was a struct
class _rpTeamD3D8MatrixTransposed3Rows:
    RwReal right_x, up_x, at_x, pos_x
    RwReal right_y, up_y, at_y, pos_y
    RwReal right_z, up_z, at_z, pos_z

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

_rpTeamD3D8MaxBonesHardwareSupported = 0

_rpTeamD3D8projViewMatrix: "_rpTeamD3D8MatrixTransposed" = None

_rpTeamD3D8UsingVertexShader = False
_rpTeamD3D8UsingLocalSpace = False
/* True if numNodes > _rpTeamD3D8MaxBonesHardwareSupported */
_rpTeamD3D8UsingTransposedMatrix = False

_rpTeamD3D8TransposedMatrix = None
_rpTeamD3D8MaxTransposedMatrix = 0

_rpTeamD3D8UnlitSkinVertexShader = 0
_rpTeamD3D8UnlitNoFogSkinVertexShader = 0

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

# #if (defined(__GNUC__) && defined(__cplusplus))  (preprocessor? i barely know her)
D3DMatrixInitMacro = (_XX, _XY, _XZ, _XW,
_YX, _YY, _YZ, _YW, \
_ZX, _ZY, _ZZ, _ZW, \
_WX, _WY, _WZ, _WW ) \
{ \
{ { { (_XX), (_XY), (_XZ), (_XW) }, \
\
# #endif /* (defined(__GNUC__) && defined(__cplusplus)) */


# #if (!defined(D3DMatrixInitMacro))
D3DMatrixInitMacro = (_XX, _XY, _XZ, _XW,
_YX, _YY, _YZ, _YW, \
_ZX, _ZY, _ZZ, _ZW, \
_WX, _WY, _WZ, _WW ) \
{ \
(_XX), (_XY), (_XZ), (_XW), \
(_YX), (_YY), (_YZ), (_YW), \
(_ZX), (_ZY), (_ZZ), (_ZW), \
(_WX), (_WY), (_WZ), (_WW) \
# #endif /* (!defined(D3DMatrixInitMacro)) */

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
NUMPRIMTYPES = 7
static const D3DPRIMITIVETYPE _RwD3D8PrimConvTable[NUMPRIMTYPES] =
    (D3DPRIMITIVETYPE)0, /* rwPRIMTYPENAPRIMTYPE */
    D3DPT_LINELIST, /* rwPRIMTYPELINELIST */
    D3DPT_LINESTRIP, /* rwPRIMTYPEPOLYLINE */
    D3DPT_TRIANGLELIST, /* rwPRIMTYPETRILIST */
    D3DPT_TRIANGLESTRIP, /* rwPRIMTYPETRISTRIP */
    D3DPT_TRIANGLEFAN, /* rwPRIMTYPETRIFAN */
    D3DPT_POINTLIST

static const RwUInt32 SkinVertexShaderDecl[] =
    D3DVSD_STREAM( 0 ),
    D3DVSD_REG( VSD_REG_POS, D3DVSDT_FLOAT3 ), /* Position */
    D3DVSD_REG( VSD_REG_WEIGHTS, D3DVSDT_FLOAT2 ), /* Weights */
    D3DVSD_REG( VSD_REG_INDICES, D3DVSDT_SHORT2 ), /* Indices */
    D3DVSD_REG( VSD_REG_NORMAL, D3DVSDT_FLOAT3 ), /* Normals */
    D3DVSD_REG( VSD_REG_TEXCOORDS, D3DVSDT_FLOAT2 ), /* Texture coordinates */
    def D3DVSD_END():
        pass  # TODO(snake): port the rest of this

    static const RwUInt32 DualSkinVertexShaderDecl[] =
    D3DVSD_STREAM( 0 ),
    D3DVSD_REG( VSD_REG_POS, D3DVSDT_FLOAT3 ), /* Position */
    D3DVSD_REG( VSD_REG_WEIGHTS, D3DVSDT_FLOAT2 ), /* Weights */
    D3DVSD_REG( VSD_REG_INDICES, D3DVSDT_SHORT2 ), /* Indices */
    D3DVSD_REG( VSD_REG_NORMAL, D3DVSDT_FLOAT3 ), /* Normals */
    D3DVSD_REG( VSD_REG_TEXCOORDS, D3DVSDT_FLOAT2 ), /* Texture coordinates */
    D3DVSD_REG( VSD_REG_TEXCOORDS2,D3DVSDT_FLOAT2 ), /* Texture coordinates */
    def D3DVSD_END():
        pass  # TODO(snake): port the rest of this

    _rpTeamD3D8SkinVertexShader = 0
_rpTeamD3D8DualSkinVertexShader = 0
_rpTeamD3D8EnvMapSkinVertexShader = 0

_rpTeamD3D8ViewMatrix: "D3DMATRIX" = None

static RwRGBAReal LightColor =
    0.0, 0.0, 0.0, 0.0

static RwV4d LightDirection =
    0.0, 0.0, 0.0, 0.0

_rpTeamD3D8LastRenderFrame = 0xffffffff

TeamSkinedPipelineIndex = TEAMPIPENULL

TeamD3D8DirectionalLightFound = False
TeamD3D8AmbientLightFound = False

# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

#
# D3D8TeamSkinDestroyVertexBuffer
# Destroy all the buffer memory
# Inputs :
# Outputs :
void: "static" = None
def D3D8TeamSkinDestroyVertexBuffer(repEntry):
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    vertexBuffer: "LPDIRECT3DVERTEXBUFFER8" = None
    numMeshes: "RwUInt32" = None
    fvf: "RwUInt32" = None
    stride: "RwUInt32" = None
    numVertices: "RwUInt32" = None
    baseIndex: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D8TeamSkinDestroyVertexBuffer"))

    resEntryHeader = (repEntry + 1)

    # Get the instanced data structures
    instancedData = (resEntryHeader + 1)

    # Save shared data
    if instancedData.managed:
        vertexBuffer = instancedData.vertexBuffer
        fvf = instancedData.vertexShader
        stride = instancedData.stride
        baseIndex = (instancedData.baseIndex - instancedData.minVert)
    else:
        vertexBuffer = None
        fvf = 0
        stride = 0
        baseIndex = 0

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
        # Check if using a vertex shader
        if fvf & D3DFVF_RESERVED0:
            _rxD3D8VertexBufferManagerDestroyNoFVF(stride, stride * numVertices, vertexBuffer, baseIndex)
        else:
            _rxD3D8VertexBufferManagerDestroy(fvf, stride * numVertices, vertexBuffer, baseIndex)

    RWRETURNVOID()

#
# TeamD3D8SkinAtomicCreateVertexBuffer
#
# Purpose:   Just create the vertex buffer
# On entry:
# On exit :
RwBool: "static" = None
def TeamD3D8SkinAtomicCreateVertexBuffer(geometry, resEntryHeader):
    flags: "RpGeometryFlag" = None
    stride: "RwUInt32" = None
    fvf: "RwUInt32" = None
    vbSize: "RwUInt32" = None
    vertexBuffer: "LPDIRECT3DVERTEXBUFFER8" = None
    baseIndex: "RwUInt32" = None
    instancedData: "RxD3D8InstanceData" = None
    numMeshes: "RwUInt32" = None
    numTextureCoords: "RwUInt32" = None

    RWFUNCTION(RWSTRING("TeamD3D8SkinAtomicCreateVertexBuffer"))

    flags = RpGeometryGetFlags(geometry)

    #
    # Calculate the stride of the vertex
    # Positions
    stride = len(RwV3d)
    fvf = D3DFVF_XYZB3 | D3DFVF_LASTBETA_UBYTE4

    # Weights
    stride += 2 * len(RwReal)

    # Indices
    stride += len(RwUInt32)

    # Normals
    RWASSERT(flags & rxGEOMETRY_NORMALS)
    stride += len(RwV3d)
    fvf |= D3DFVF_NORMAL

    # Texture coordinates
    numTextureCoords = RpGeometryGetNumTexCoordSets(geometry)
    RWASSERT(numTextureCoords>=1 and numTextureCoords<=2)
    if numTextureCoords == 1:
        stride += 1 * len(RwTexCoords)
        fvf |= D3DFVF_TEX1
    elif numTextureCoords == 2:
        stride += 2 * len(RwTexCoords)
        fvf |= D3DFVF_TEX2

    #
    # Create the vertex buffer
    vbSize = stride * geometry.numVertices

    if False == _rxD3D8VertexBufferManagerCreateNoFVF(stride, vbSize, (void **)&vertexBuffer, baseIndex):
        RWRETURN(False)

    # Get the first instanced data structures
    instancedData = (resEntryHeader + 1)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        instancedData.stride = stride

        if RpMatFXMaterialGetEffects(instancedData.material) == rpMATFXEFFECTENVMAP:
            instancedData.vertexShader = _rpTeamD3D8EnvMapSkinVertexShader
        elif numTextureCoords == 1:
            instancedData.vertexShader = _rpTeamD3D8SkinVertexShader
        elif numTextureCoords == 2:
            instancedData.vertexShader = _rpTeamD3D8DualSkinVertexShader
        else:
            instancedData.vertexShader = fvf

        if vertexBuffer == None:
            instancedData.managed = False
        else:
            instancedData.managed = True

            instancedData.vertexBuffer = vertexBuffer
            instancedData.baseIndex = baseIndex + instancedData.minVert

        instancedData += 1
    while numMeshes -= 1:

        RWRETURN(True)

#
# TeamD3D8SkinAtomicInstance
#
# Purpose:   Fill the vertex buffer
# On entry:
# On exit :
RwBool: "static" = None
def TeamD3D8SkinAtomicInstance(atomic, resEntryHeader, numNodes):
    geometry: "RpGeometry" = None
    instancedData: "RxD3D8InstanceData" = None
    stride: "RwUInt32" = None
    vertexData: "RwUInt8" = None

    RWFUNCTION(RWSTRING("TeamD3D8SkinAtomicInstance"))

    geometry = RpAtomicGetGeometry(atomic)

    # Create vertex buffer
    TeamD3D8SkinAtomicCreateVertexBuffer(geometry, resEntryHeader)

    # Get the first instanced data structures
    instancedData = (resEntryHeader + 1)

    stride = instancedData.stride

    #
    # Fill static information of the vertex buffer
    if SUCCEEDED(IDirect3DVertexBuffer8_Lock(instancedData.vertexBuffer, (instancedData.baseIndex - instancedData.minVert) * stride, geometry.numVertices * stride, vertexData, D3DLOCK_NOSYSLOCK)):
        skin: "RpSkin" = None
        numTextureCoords: "RwUInt32" = None
        numVertices: "RwUInt32" = None
        vertexBuffer: "RwUInt8" = None
        pos: "RwV3d" = None
        normal: "RwV3d" = None
        offset = 0

        # Positions
        pos = geometry.morphTarget[0].verts

        vertexBuffer = vertexData
        numVertices = geometry.numVertices
        while numVertices -= 1:
            *(vertexBuffer) = *pos
            vertexBuffer += stride
            pos += 1
        offset = len(RwV3d)

        skin = *RPSKINGEOMETRYGETCONSTDATA(geometry)
        RWASSERT(skin != None)

        #
        # Weights
        if True:  # scoped block (python does not have those, so here is an if)
            weights: "RwMatrixWeights" = None

            weights = skin.vertexMaps.matrixWeights

            vertexBuffer = vertexData + offset
            numVertices = geometry.numVertices
            while numVertices -= 1:
                (vertexBuffer)[0] = weights.w0
                (vertexBuffer)[1] = 1. - weights.w0
                vertexBuffer += stride
                weights += 1

            offset += len(RwReal) * 2

        # Indices
        if numNodes <= _rpTeamD3D8MaxBonesHardwareSupported:
            indices: "RwUInt32" = None

            indices = skin.vertexMaps.matrixIndices

            vertexBuffer = vertexData + offset
            numVertices = geometry.numVertices
            while numVertices -= 1:
                index = *indices

                (vertexBuffer)[0] = ((index & 0xFF) * NUM_ROWS)
                (vertexBuffer)[1] = (((index >> 8) & 0xFF) * NUM_ROWS)
                vertexBuffer += stride
                indices += 1

            offset += len(RwUInt32)
        else:
            usedToIndex = [None] * 256  # was RwChar[256]

            numUsedBones = skin.boneData.numUsedBones
            usedBones = skin.boneData.usedBoneList
            indices: "RwUInt32" = None
            n = 0

            RWASSERT(numUsedBones <= _rpTeamD3D8MaxBonesHardwareSupported)

            usedToIndex[0] = 0
            /* Used for 1 weight vertex */
            for n in range(1, numNodes):
                usedToIndex[n] = (RwChar)0xff

            for n in range(0, numUsedBones):
                usedToIndex[usedBones[n]] = n

            indices = skin.vertexMaps.matrixIndices

            vertexBuffer = vertexData + offset
            numVertices = geometry.numVertices
            while numVertices -= 1:
                index = *indices
                index0 = usedToIndex[index & 0xFF]
                index1 = usedToIndex[(index >> 8) & 0xFF]

                RWASSERT(index0 < numUsedBones)
                RWASSERT(index1 < numUsedBones)

                (vertexBuffer)[0] = (index0 * NUM_ROWS)
                (vertexBuffer)[1] = (index1 * NUM_ROWS)
                vertexBuffer += stride
                indices += 1

            offset += len(RwUInt32)

        # Normals
        normal = ((geometry.morphTarget[0].normals))
        RWASSERT(normal != None)

        vertexBuffer = vertexData + offset
        numVertices = geometry.numVertices
        while numVertices -= 1:
            *(vertexBuffer) = *normal
            vertexBuffer += stride
            normal += 1
        offset += len(RwV3d)

        # Get number of texture coordinates
        numTextureCoords = RpGeometryGetNumTexCoordSets(geometry)
        RWASSERT(numTextureCoords >= 1 and numTextureCoords <= 2)

        # Texture coordinates
        if numTextureCoords:
            n: "RwUInt32" = None

            for n in range(0, numTextureCoords):
                texCoord = ((geometry.texCoords[n]))

                vertexBuffer = vertexData + offset
                numVertices = geometry.numVertices

                # #if defined(NOASM)
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    *(vertexBuffer) = *texCoord
                    vertexBuffer += stride
                    texCoord += 1
                while numVertices -= 1:
                    # #else
                    _asm
                    mov esi, texCoord
                    mov edi, vertexBuffer
                    mov edx, stride
                    mov ecx, numVertices
                    beginloop:
                        pass  # TODO(snake): port the rest of this
                    mov eax, dword ptr[esi]
                    mov ebx, dword ptr[esi+4]
                    mov dword ptr[edi], eax
                    mov dword ptr[edi+4], ebx
                    add esi, 8
                    add edi, edx
                    ecx: "dec" = None
                    beginloop: "jnz" = None
                # #endif

                offset += len(RwTexCoords)

        IDirect3DVertexBuffer8_Unlock(instancedData.vertexBuffer)

    RWRETURN(True)

#
# TeamD3D8SkinInstance
#
# Purpose:   To instance.
#
# On entry:
#
# On exit :
static RwResEntry *
def TeamD3D8SkinInstance(atomic, owner, resEntryPointer, meshHeader, numNodes):
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    resEntry: "RwResEntry" = None
    mesh: "RpMesh" = None
    numMeshes: "RwInt16" = None
    size: "RwUInt32" = None

    RWFUNCTION(RWSTRING("TeamD3D8SkinInstance"))

    #
    # Calculate the amount of memory to allocate

    # RxD3D8ResEntryHeader, stores serialNumber & numMeshes
    size = len(RxD3D8ResEntryHeader)

    # RxD3D8InstanceData structures, one for each mesh
    size += len(RxD3D8InstanceData) * meshHeader.numMeshes

    #
    # Allocate the resource entry
    resEntry = RwResourcesAllocateResEntry(owner, resEntryPointer, size, D3D8TeamSkinDestroyVertexBuffer)
    RWASSERT(None != resEntry)

    # Blank the RxD3D8ResEntryHeader & RxD3D8InstanceData's to '0'
    memset((resEntry + 1), 0, size)

    #
    # Initialize the RxD3D8ResEntryHeader
    resEntryHeader = (resEntry + 1)

    # Set the serial number
    resEntryHeader.serialNumber = meshHeader.serialNum

    # Set the number of meshes
    resEntryHeader.numMeshes = meshHeader.numMeshes

    # Get the first RxD3D8InstanceData pointer
    instancedData = (resEntryHeader + 1)

    mesh = (meshHeader + 1)
    numMeshes = meshHeader.numMeshes
    while numMeshes -= 1:
        numIndices = mesh.numIndices

        #
        # Number of vertices and Min vertex index,
        # (needed for instancing & reinstancing)
        _rwD3D8MeshGetNumVerticesMinIndex(mesh.indices, numIndices, instancedData.numVertices, instancedData.minVert)

        # Primitive type
        instancedData.primType = _RwD3D8PrimConvTable[RpMeshHeaderGetPrimType(meshHeader)]

        # The number of indices
        instancedData.numIndices = numIndices

        # Material
        instancedData.material = mesh.material

        # Vertex shader
        instancedData.vertexShader = 0

        # The vertex format stride
        instancedData.stride = 0

        # Initialize the vertex buffers pointers
        instancedData.vertexBuffer = None

        # Initialize vertex buffer
        instancedData.baseIndex = 0

        instancedData.managed = True

        # Initialize vertex alpha to FALSE
        instancedData.vertexAlpha = False

        #
        # Set the index buffer

        # Initialize the index buffers pointers
        if RwD3D8IndexBufferCreate(numIndices, &(instancedData.indexBuffer)):
            indexBuffer: "RxVertexIndex" = None

            if D3D_OK == IDirect3DIndexBuffer8_Lock(instancedData.indexBuffer, 0, 0, (RwUInt8 **)&indexBuffer, 0):
                if instancedData.minVert:
                    indexSrc: "RxVertexIndex" = None

                    indexSrc = mesh.indices

                    while numIndices -= 1:
                        *indexBuffer = ((*indexSrc) - instancedData.minVert)

                        indexBuffer += 1
                        indexSrc += 1
                else:
                    memcpy(indexBuffer, mesh.indices, len(RxVertexIndex) * numIndices)

                IDirect3DIndexBuffer8_Unlock(instancedData.indexBuffer)

        instancedData += 1
        mesh += 1

    #
    # Call the instance callback
    TeamD3D8SkinAtomicInstance(atomic, resEntryHeader, numNodes)

    RWRETURN(resEntry)

#
# TeamD3D8MatrixMultiplyTranspose3Rows
#
# On entry   : Dest matrix pointer, two source matrix pointers
# On exit    : Matrix pointer contains transposed result
void: "static" = None
def TeamD3D8MatrixMultiplyTranspose3Rows(dstMat, matA, matB):
    RWFUNCTION(RWSTRING("TeamD3D8MatrixMultiplyTranspose3Rows"))
    RWASSERT(dstMat)
    RWASSERT(matA)
    RWASSERT(matB)

    # Multiply out right
    dstMat.right_x =
    (matA.right.x * matB.right.x) +
    (matA.right.y * matB.up.x) +
    (matA.right.z * matB.at.x)
    dstMat.right_y =
    (matA.right.x * matB.right.y) +
    (matA.right.y * matB.up.y) +
    (matA.right.z * matB.at.y)
    dstMat.right_z =
    (matA.right.x * matB.right.z) +
    (matA.right.y * matB.up.z) +
    (matA.right.z * matB.at.z)

    # Then up
    dstMat.up_x =
    (matA.up.x * matB.right.x) +
    (matA.up.y * matB.up.x) +
    (matA.up.z * matB.at.x)
    dstMat.up_y =
    (matA.up.x * matB.right.y) +
    (matA.up.y * matB.up.y) +
    (matA.up.z * matB.at.y)
    dstMat.up_z =
    (matA.up.x * matB.right.z) +
    (matA.up.y * matB.up.z) +
    (matA.up.z * matB.at.z)

    # Then at
    dstMat.at_x =
    (matA.at.x * matB.right.x) +
    (matA.at.y * matB.up.x) +
    (matA.at.z * matB.at.x)
    dstMat.at_y =
    (matA.at.x * matB.right.y) +
    (matA.at.y * matB.up.y) +
    (matA.at.z * matB.at.y)
    dstMat.at_z =
    (matA.at.x * matB.right.z) +
    (matA.at.y * matB.up.z) +
    (matA.at.z * matB.at.z)

    # Then pos - this is different because there is an extra add
    # (implicit 1 (one) in bottom right of matrix)
    dstMat.pos_x =
    (matA.pos.x * matB.right.x) +
    (matA.pos.y * matB.up.x) +
    (matA.pos.z * matB.at.x) +
    ( /* (1*) */ matB.pos.x)
    dstMat.pos_y =
    (matA.pos.x * matB.right.y) +
    (matA.pos.y * matB.up.y) +
    (matA.pos.z * matB.at.y) +
    ( /* (1*) */ matB.pos.y)
    dstMat.pos_z =
    (matA.pos.x * matB.right.z) +
    (matA.pos.y * matB.up.z) +
    (matA.pos.z * matB.at.z) +
    ( /* (1*) */ matB.pos.z)

    # And that's all folks
    RWRETURNVOID()

#
# TeamD3D8MatrixMultiplyTranspose
#
# On entry   : Dest matrix pointer, two source matrix pointers
# On exit    : Matrix pointer contains transposed result
void: "static" = None
def TeamD3D8MatrixMultiplyTranspose(dstMat, matA, matB):
    RWFUNCTION(RWSTRING("TeamD3D8MatrixMultiplyTranspose"))
    RWASSERT(dstMat)
    RWASSERT(matA)
    RWASSERT(matB)

    # Multiply out right
    dstMat.right_x =
    (matA.m[0][0] * matB.m[0][0]) +
    (matA.m[0][1] * matB.m[1][0]) +
    (matA.m[0][2] * matB.m[2][0]) +
    (matA.m[0][3] * matB.m[3][0])
    dstMat.right_y =
    (matA.m[0][0] * matB.m[0][1]) +
    (matA.m[0][1] * matB.m[1][1]) +
    (matA.m[0][2] * matB.m[2][1]) +
    (matA.m[0][3] * matB.m[3][1])
    dstMat.right_z =
    (matA.m[0][0] * matB.m[0][2]) +
    (matA.m[0][1] * matB.m[1][2]) +
    (matA.m[0][2] * matB.m[2][2]) +
    (matA.m[0][3] * matB.m[3][2])
    dstMat.right_w =
    (matA.m[0][0] * matB.m[0][3]) +
    (matA.m[0][1] * matB.m[1][3]) +
    (matA.m[0][2] * matB.m[2][3]) +
    (matA.m[0][3] * matB.m[3][3])

    # Then up
    dstMat.up_x =
    (matA.m[1][0] * matB.m[0][0]) +
    (matA.m[1][1] * matB.m[1][0]) +
    (matA.m[1][2] * matB.m[2][0]) +
    (matA.m[1][3] * matB.m[3][0])
    dstMat.up_y =
    (matA.m[1][0] * matB.m[0][1]) +
    (matA.m[1][1] * matB.m[1][1]) +
    (matA.m[1][2] * matB.m[2][1]) +
    (matA.m[1][3] * matB.m[3][1])
    dstMat.up_z =
    (matA.m[1][0] * matB.m[0][2]) +
    (matA.m[1][1] * matB.m[1][2]) +
    (matA.m[1][2] * matB.m[2][2]) +
    (matA.m[1][3] * matB.m[3][2])
    dstMat.up_w =
    (matA.m[1][0] * matB.m[0][3]) +
    (matA.m[1][1] * matB.m[1][3]) +
    (matA.m[1][2] * matB.m[2][3]) +
    (matA.m[1][3] * matB.m[3][3])

    # Then at
    dstMat.at_x =
    (matA.m[2][0] * matB.m[0][0]) +
    (matA.m[2][1] * matB.m[1][0]) +
    (matA.m[2][2] * matB.m[2][0]) +
    (matA.m[2][3] * matB.m[3][0])
    dstMat.at_y =
    (matA.m[2][0] * matB.m[0][1]) +
    (matA.m[2][1] * matB.m[1][1]) +
    (matA.m[2][2] * matB.m[2][1]) +
    (matA.m[2][3] * matB.m[3][1])
    dstMat.at_z =
    (matA.m[2][0] * matB.m[0][2]) +
    (matA.m[2][1] * matB.m[1][2]) +
    (matA.m[2][2] * matB.m[2][2]) +
    (matA.m[2][3] * matB.m[3][2])
    dstMat.at_w =
    (matA.m[2][0] * matB.m[0][3]) +
    (matA.m[2][1] * matB.m[1][3]) +
    (matA.m[2][2] * matB.m[2][3]) +
    (matA.m[2][3] * matB.m[3][3])

    # Then pos
    dstMat.pos_x =
    (matA.m[3][0] * matB.m[0][0]) +
    (matA.m[3][1] * matB.m[1][0]) +
    (matA.m[3][2] * matB.m[2][0]) +
    (matA.m[3][3] * matB.m[3][0])
    dstMat.pos_y =
    (matA.m[3][0] * matB.m[0][1]) +
    (matA.m[3][1] * matB.m[1][1]) +
    (matA.m[3][2] * matB.m[2][1]) +
    (matA.m[3][3] * matB.m[3][1])
    dstMat.pos_z =
    (matA.m[3][0] * matB.m[0][2]) +
    (matA.m[3][1] * matB.m[1][2]) +
    (matA.m[3][2] * matB.m[2][2]) +
    (matA.m[3][3] * matB.m[3][2])
    dstMat.pos_w =
    (matA.m[3][0] * matB.m[0][3]) +
    (matA.m[3][1] * matB.m[1][3]) +
    (matA.m[3][2] * matB.m[2][3]) +
    (matA.m[3][3] * matB.m[3][3])

    # And that's all folks
    RWRETURNVOID()

#
# _rwTeamD3D8SkinMatrixMultiplyTranspose
#
# On entry   : Dest matrix pointer, two source matrix pointers
# On exit    : Matrix pointer contains transposed result
void
_rwTeamD3D8SkinMatrixMultiplyTranspose(_rpTeamD3D8MatrixTransposed *dstMat, const RwMatrix *matA, const _rpTeamD3D8MatrixTransposed *matB)
    RWFUNCTION(RWSTRING("_rwTeamD3D8SkinMatrixMultiplyTranspose"))
    RWASSERT(dstMat)
    RWASSERT(matA)
    RWASSERT(matB)

    # Multiply out right
    dstMat.right_x =
    (matA.right.x * matB.right_x) +
    (matA.right.y * matB.up_x) +
    (matA.right.z * matB.at_x)
    dstMat.right_y =
    (matA.right.x * matB.right_y) +
    (matA.right.y * matB.up_y) +
    (matA.right.z * matB.at_y)
    dstMat.right_z =
    (matA.right.x * matB.right_z) +
    (matA.right.y * matB.up_z) +
    (matA.right.z * matB.at_z)
    dstMat.right_w =
    (matA.right.x * matB.right_w) +
    (matA.right.y * matB.up_w) +
    (matA.right.z * matB.at_w)

    # Then up
    dstMat.up_x =
    (matA.up.x * matB.right_x) +
    (matA.up.y * matB.up_x) +
    (matA.up.z * matB.at_x)
    dstMat.up_y =
    (matA.up.x * matB.right_y) +
    (matA.up.y * matB.up_y) +
    (matA.up.z * matB.at_y)
    dstMat.up_z =
    (matA.up.x * matB.right_z) +
    (matA.up.y * matB.up_z) +
    (matA.up.z * matB.at_z)
    dstMat.up_w =
    (matA.up.x * matB.right_w) +
    (matA.up.y * matB.up_w) +
    (matA.up.z * matB.at_w)

    # Then at
    dstMat.at_x =
    (matA.at.x * matB.right_x) +
    (matA.at.y * matB.up_x) +
    (matA.at.z * matB.at_x)
    dstMat.at_y =
    (matA.at.x * matB.right_y) +
    (matA.at.y * matB.up_y) +
    (matA.at.z * matB.at_y)
    dstMat.at_z =
    (matA.at.x * matB.right_z) +
    (matA.at.y * matB.up_z) +
    (matA.at.z * matB.at_z)
    dstMat.at_w =
    (matA.at.x * matB.right_w) +
    (matA.at.y * matB.up_w) +
    (matA.at.z * matB.at_w)

    # Then pos - this is different because there is an extra add
    # (implicit 1 (one) in bottom right of matrix)
    dstMat.pos_x =
    (matA.pos.x * matB.right_x) +
    (matA.pos.y * matB.up_x) +
    (matA.pos.z * matB.at_x) +
    ( /* (1*) */ matB.pos_x)
    dstMat.pos_y =
    (matA.pos.x * matB.right_y) +
    (matA.pos.y * matB.up_y) +
    (matA.pos.z * matB.at_y) +
    ( /* (1*) */ matB.pos_y)
    dstMat.pos_z =
    (matA.pos.x * matB.right_z) +
    (matA.pos.y * matB.up_z) +
    (matA.pos.z * matB.at_z) +
    ( /* (1*) */ matB.pos_z)
    dstMat.pos_w =
    (matA.pos.x * matB.right_w) +
    (matA.pos.y * matB.up_w) +
    (matA.pos.z * matB.at_w) +
    ( /* (1*) */ matB.pos_w)

    # And that's all folks
    RWRETURNVOID()

#
# TeamD3D8EnvMapMatrixMultiplyTranspose
#
# On entry   : Dest matrix pointer, two source matrix pointers
# On exit    : Matrix pointer contains transposed result
void: "static" = None
def TeamD3D8EnvMapMatrixMultiplyTranspose(dstMat, matA, matB):
    RWFUNCTION(RWSTRING("TeamD3D8EnvMapMatrixMultiplyTranspose"))
    RWASSERT(dstMat)
    RWASSERT(matA)
    RWASSERT(matB)

    # Multiply out right
    dstMat.right_x =
    (matA.m[0][0] * matB.m[0][0]) +
    (matA.m[0][1] * matB.m[1][0]) +
    (matA.m[0][2] * matB.m[2][0]) +
    (matA.m[0][3] * matB.m[3][0])
    dstMat.right_y =
    (matA.m[0][0] * matB.m[0][1]) +
    (matA.m[0][1] * matB.m[1][1]) +
    (matA.m[0][2] * matB.m[2][1]) +
    (matA.m[0][3] * matB.m[3][1])

    # Then up
    dstMat.up_x =
    (matA.m[1][0] * matB.m[0][0]) +
    (matA.m[1][1] * matB.m[1][0]) +
    (matA.m[1][2] * matB.m[2][0]) +
    (matA.m[1][3] * matB.m[3][0])
    dstMat.up_y =
    (matA.m[1][0] * matB.m[0][1]) +
    (matA.m[1][1] * matB.m[1][1]) +
    (matA.m[1][2] * matB.m[2][1]) +
    (matA.m[1][3] * matB.m[3][1])

    # Then at
    dstMat.at_x =
    (matA.m[2][0] * matB.m[0][0]) +
    (matA.m[2][1] * matB.m[1][0]) +
    (matA.m[2][2] * matB.m[2][0]) +
    (matA.m[2][3] * matB.m[3][0])
    dstMat.at_y =
    (matA.m[2][0] * matB.m[0][1]) +
    (matA.m[2][1] * matB.m[1][1]) +
    (matA.m[2][2] * matB.m[2][1]) +
    (matA.m[2][3] * matB.m[3][1])

    # Then pos
    dstMat.pos_x = matB.m[3][0]
    dstMat.pos_y = matB.m[3][1]

    # And that's all folks
    RWRETURNVOID()

#
# _rpTeamD3D8SetVertexShaderMaterialColor
void
_rpTeamD3D8SetVertexShaderMaterialColor(const RpMaterial *mat)
    color = &mat.color
    ambScale = mat.surfaceProps.ambient
    diffScale = mat.surfaceProps.diffuse

    matColor: "RwRGBAReal" = None
    modAmbientColor: "RwRGBAReal" = None
    modLightColor: "RwRGBAReal" = None

    RWFUNCTION(RWSTRING("_rpTeamD3D8SetVertexShaderMaterialColor"))

    if *(color) != 0xffffffff:
        matColor.red = color.red * COLORSCALAR
        matColor.green = color.green * COLORSCALAR
        matColor.blue = color.blue * COLORSCALAR
        matColor.alpha = color.alpha * COLORSCALAR

        modAmbientColor.red = matColor.red * AmbientSaturated.red * ambScale
        modAmbientColor.green = matColor.green * AmbientSaturated.green * ambScale
        modAmbientColor.blue = matColor.blue * AmbientSaturated.blue * ambScale
        modAmbientColor.alpha = 1.

        modLightColor.red = matColor.red * LightColor.red * diffScale
        modLightColor.green = matColor.green * LightColor.green * diffScale
        modLightColor.blue = matColor.blue * LightColor.blue * diffScale
        modLightColor.alpha = 1.
    else:
        matColor.red = 1.
        matColor.green = 1.
        matColor.blue = 1.
        matColor.alpha = 1.

        modAmbientColor.red = AmbientSaturated.red * ambScale
        modAmbientColor.green = AmbientSaturated.green * ambScale
        modAmbientColor.blue = AmbientSaturated.blue * ambScale
        modAmbientColor.alpha = 1.

        modLightColor.red = LightColor.red * diffScale
        modLightColor.green = LightColor.green * diffScale
        modLightColor.blue = LightColor.blue * diffScale
        modLightColor.alpha = 1.

    # Set material alpha
    modAmbientColor.alpha = matColor.alpha

    # Set light colors
    RwD3D8SetVertexShaderConstant(VSCONST_REG_AMBIENT_OFFSET, (const void *)&modAmbientColor, VSCONST_REG_AMBIENT_SIZE)

    RwD3D8SetVertexShaderConstant(VSCONST_REG_DIR_LIGHT_OFFSET + 1, (const void *)&modLightColor, 1)

    # Set envmap texture matrix
    if RpMatFXMaterialGetEffects(mat) == rpMATFXEFFECTENVMAP:
        #
        # Unlike the FFP matFX pipeline, all these matrices are transposed
        # to enable easier calcualtions in the vertex shader
        static const D3DMATRIX texMat =
        D3DMatrixInitMacro(0.5, 0.0, 0.0, 0.0, 0.0,-0.5, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.5, 0.5, 0.0, 0.0)

        result: "_rpTeamD3D8MatrixTransposed" = None

        frame: "RwFrame" = None

        frame = RpMatFXMaterialGetEnvMapFrame(mat)
        if frame:
            envMtx: "RwMatrix" = None
            invMtx: "RwMatrix" = None

            # Transfrom the normals by the inverse of the env maps frame
            envMtx = RwFrameGetLTM(frame)

            RwMatrixInvert(invMtx, envMtx)

            invMtx.right.x = -invMtx.right.x
            invMtx.right.y = -invMtx.right.y
            invMtx.right.z = -invMtx.right.z

            invMtx.flags = 0
            invMtx.pad1 = 0
            invMtx.pad2 = 0
            *((RwReal *)&(invMtx.pad3)) = 1.0

            TeamD3D8EnvMapMatrixMultiplyTranspose(result, (const D3DMATRIX *)&invMtx, texMat)
        else:
            TeamD3D8EnvMapMatrixMultiplyTranspose(result, _rpTeamD3D8ViewMatrix, texMat)

        # pack relevant 2 rows into constant registers
        RwD3D8SetVertexShaderConstant( VSCONST_REG_ENV_OFFSET, result, VSCONST_REG_ENV_SIZE )

    RWRETURNVOID()

#
# _rpTeamD3D8UpdateLights
#
# Purpose:
#
# On entry:
# .
# On exit :
void: "static" = None
def TeamD3D8SetDirectionalLight(light):
    at: "RwV3d" = None
    color: "RwRGBAReal" = None

    RWFUNCTION(RWSTRING("TeamD3D8SetDirectionalLight"))

    #
    # Prepare light for the vertex shader pipeline

    # Set the lights direction
    at = RwMatrixGetAt(RwFrameGetLTM(RpLightGetFrame(light)))

    LightDirection.x = at.x
    LightDirection.y = at.y
    LightDirection.z = at.z
    LightDirection.w = 0.0
    /* Use self for clamping */

    # Set the light color
    color = RpLightGetColor(light)

    LightColor = *color

    #
    # Prepare light for the non vertex shader pipeline
    _rwD3D8LightDirectionalEnable(light)

    RWRETURNVOID()

void
_rpTeamD3D8UpdateLights(const RpTeam *team)
    RWFUNCTION(RWSTRING("_rpTeamD3D8UpdateLights"))

    TeamD3D8DirectionalLightFound = False
    TeamD3D8AmbientLightFound = False

    AmbientSaturated.red = 0.0
    AmbientSaturated.green = 0.0
    AmbientSaturated.blue = 0.0
    AmbientSaturated.alpha = 1.0

    if team.lights[rpTEAMDIRECTIONAL1LIGHT] != None:
        TeamD3D8SetDirectionalLight(team.lights[rpTEAMDIRECTIONAL1LIGHT])

        TeamD3D8DirectionalLightFound = True

    if team.lights[rpTEAMAMBIENTLIGHT] != None:
        color: "RwRGBAReal" = None

        color = RpLightGetColor(team.lights[rpTEAMAMBIENTLIGHT])

        AmbientSaturated.red += color.red
        AmbientSaturated.green += color.green
        AmbientSaturated.blue += color.blue

        TeamD3D8AmbientLightFound = True

    if TeamD3D8DirectionalLightFound and TeamD3D8AmbientLightFound:
        _rwD3D8LightsEnable(True, rpATOMIC)

        RWRETURNVOID()

    # Find world lights
    if None != RWSRCGLOBAL(curWorld):
        world: "RpWorld" = None
        cur: "RwLLLink" = None
        end: "RwLLLink" = None

        world = RWSRCGLOBAL(curWorld)

        cur = rwLinkListGetFirstLLLink(world.directionalLightList)
        end = rwLinkListGetTerminator(world.directionalLightList)
        while cur != end:
            RpLight *const light =
            rwLLLinkGetData(cur, RpLight, inWorld)

            # NB light may actually be a dummyTie from a enclosing ForAll
            if light and (rwObjectTestFlags(light, rpLIGHTLIGHTATOMICS)):
                if RpLightGetType(light) == rpLIGHTDIRECTIONAL:
                    if not TeamD3D8DirectionalLightFound:
                        TeamD3D8SetDirectionalLight(light)

                        TeamD3D8DirectionalLightFound = True
                elif RpLightGetType(light) == rpLIGHTAMBIENT:
                    if not TeamD3D8AmbientLightFound:
                        color: "RwRGBAReal" = None

                        color = RpLightGetColor(light)

                        AmbientSaturated.red += color.red
                        AmbientSaturated.green += color.green
                        AmbientSaturated.blue += color.blue

                        TeamD3D8AmbientLightFound = True

                if TeamD3D8DirectionalLightFound and TeamD3D8AmbientLightFound:
                    _rwD3D8LightsEnable(True, rpATOMIC)

                    RWRETURNVOID()

            # Next
            cur = rwLLLinkGetNext(cur)

    if not TeamD3D8DirectionalLightFound:
        LightColor.red = 0.0
        LightColor.green = 0.0
        LightColor.blue = 0.0
        LightColor.alpha = 1.0

        LightDirection.x = 0.0
        LightDirection.y = 0.0
        LightDirection.z = 0.0
        LightDirection.w = 0.0

    _rwD3D8LightsEnable(False, rpATOMIC)

    RWRETURNVOID()

#
# TeamD3D8ComputeProjViewWorld
void: "static" = None
def TeamD3D8ComputeProjViewWorld(projViewWorldMatrix):
    projMatrix: "D3DMATRIX" = None

    RWFUNCTION(RWSTRING("TeamD3D8ComputeProjViewWorld"))
    RWASSERT( projViewWorldMatrix != None )

    #
    # Projection matrix
    RwD3D8GetTransform(D3DTS_PROJECTION, projMatrix)

    #
    # View matrix - (camera matrix)
    RwD3D8GetTransform(D3DTS_VIEW, _rpTeamD3D8ViewMatrix)

    TeamD3D8MatrixMultiplyTranspose(projViewWorldMatrix, _rpTeamD3D8ViewMatrix, projMatrix)

    RWRETURNVOID()

void: "static" = None
def TeamD3D8SetVertexShaderConstants(atomic, skin, numBones):
    RWFUNCTION(RWSTRING("TeamD3D8SetVertexShaderConstants"))
    RWASSERT( atomic != None )

    # Calculate world constants
    if _rpTeamD3D8LastRenderFrame != RWSRCGLOBAL(renderFrame):
        TeamD3D8ComputeProjViewWorld(_rpTeamD3D8projViewMatrix)

        _rpTeamD3D8LastRenderFrame = RWSRCGLOBAL(renderFrame)

    # Set light direction
    RwD3D8SetVertexShaderConstant(VSCONST_REG_DIR_LIGHT_OFFSET, (const void *)&LightDirection, 1)

    if not _rpTeamD3D8UsingLocalSpace:
        matrixArray: "RwV4d" = None

        #
        # Set the constant registers with the combined
        # camera & projection matrix
        RwD3D8SetVertexShaderConstant(VSCONST_REG_TRANSFORM_OFFSET, (const void *)&_rpTeamD3D8projViewMatrix, VSCONST_REG_TRANSFORM_SIZE)

        # Set the bone matrixs
        matrixArray = _rpTeamSkinGetCurrentMatrixCache()

        if skin.boneData.numUsedBones < numBones:
            numUsedBones = skin.boneData.numUsedBones
            usedBones = skin.boneData.usedBoneList
            n = 0

            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                baseIndex = n

                while n < numUsedBones - 1 and usedBones[n] + 1 == usedBones[n + 1]:
                    n += 1
                n += 1

                RwD3D8SetVertexShaderConstant(VSCONST_REG_MATRIX_OFFSET + usedBones[baseIndex] * NUM_ROWS, (matrixArray + usedBones[baseIndex] * NUM_ROWS), (n - baseIndex) * NUM_ROWS)
            while n < numUsedBones:
                pass  # TODO(snake): port the rest of this
            else:
                RwD3D8SetVertexShaderConstant(VSCONST_REG_MATRIX_OFFSET, matrixArray, numBones * NUM_ROWS)
    else:
        frame = RpAtomicGetFrame(atomic)
        ltm = RwFrameGetLTM(frame)
        projViewWorldMatrix: "_rpTeamD3D8MatrixTransposed" = None

        _rwTeamD3D8SkinMatrixMultiplyTranspose( projViewWorldMatrix, ltm, _rpTeamD3D8projViewMatrix)

        #
        # Set the constant registers with the combined
        # camera & projection matrix
        RwD3D8SetVertexShaderConstant(VSCONST_REG_TRANSFORM_OFFSET, (const void *)&projViewWorldMatrix, VSCONST_REG_TRANSFORM_SIZE)

        if not _rpTeamD3D8UsingTransposedMatrix:
            numUsedBones = skin.boneData.numUsedBones
            usedBones = skin.boneData.usedBoneList
            const RwMatrix *sourceMatrix =
            _rpTeamSkinGetCurrentMatrixCache()
            n: "RwUInt32" = None

            if _rpTeamD3D8MaxTransposedMatrix < numUsedBones:
                _rpTeamD3D8MaxTransposedMatrix = numUsedBones

                if _rpTeamD3D8TransposedMatrix == None:
                    _rpTeamD3D8TransposedMatrix =
                    (_rpTeamD3D8MatrixTransposed3Rows *)
                    RwMalloc(numUsedBones * len(_rpTeamD3D8MatrixTransposed3Rows), rwID_TEAMPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
                else:
                    _rpTeamD3D8TransposedMatrix =
                    (_rpTeamD3D8MatrixTransposed3Rows *)
                    RwRealloc(_rpTeamD3D8TransposedMatrix, numUsedBones * len(_rpTeamD3D8MatrixTransposed3Rows), rwID_TEAMPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)

            for n in range(0, numUsedBones):
                currentMatrix = &(sourceMatrix[usedBones[n]])
                _rpTeamD3D8MatrixTransposed3Rows *transposedMatrix =
                &(_rpTeamD3D8TransposedMatrix[n])

                transposedMatrix.right_x = currentMatrix.right.x
                transposedMatrix.right_y = currentMatrix.right.y
                transposedMatrix.right_z = currentMatrix.right.z
                transposedMatrix.up_x = currentMatrix.up.x
                transposedMatrix.up_y = currentMatrix.up.y
                transposedMatrix.up_z = currentMatrix.up.z
                transposedMatrix.at_x = currentMatrix.at.x
                transposedMatrix.at_y = currentMatrix.at.y
                transposedMatrix.at_z = currentMatrix.at.z
                transposedMatrix.pos_x = currentMatrix.pos.x
                transposedMatrix.pos_y = currentMatrix.pos.y
                transposedMatrix.pos_z = currentMatrix.pos.z

            RwD3D8SetVertexShaderConstant(VSCONST_REG_MATRIX_OFFSET, _rpTeamD3D8TransposedMatrix, numUsedBones * NUM_ROWS)
        else:
            numUsedBones = skin.boneData.numUsedBones
            usedBones = skin.boneData.usedBoneList
            const _rpTeamD3D8MatrixTransposed *sourceMatrix =
            _rpTeamSkinGetCurrentMatrixCache()
            n: "RwUInt32" = None

            for n in range(0, numUsedBones):
                RwD3D8SetVertexShaderConstant(VSCONST_REG_MATRIX_OFFSET + n * NUM_ROWS, (const void *)&(sourceMatrix[usedBones[n]]), NUM_ROWS)

    RWRETURNVOID()

RwBool
_rxTeamD3D8SkinnedAtomicAllInOneNode(RxPipelineNodeInstance *self, const RxPipelineNodeParam *params)
    atomic: "RpAtomic" = None
    hierarchy: "RpHAnimHierarchy" = None
    geometry: "RpGeometry" = None
    retVal: "RwBool" = None

    RWFUNCTION(RWSTRING("_rxTeamD3D8SkinnedAtomicAllInOneNode"))
    RWASSERT(None != params)

    atomic = RxPipelineNodeParamGetData(params)
    RWASSERT(None != atomic)

    hierarchy = RpHAnimFrameGetHierarchy(_rpTeamPlayerGetCurrentPlayer().frame)

    RPSKINATOMICGETDATA(atomic).hierarchy = hierarchy

    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT(None != geometry)

    if hierarchy != None:
        skin: "RpSkin" = None

        skin = *RPSKINGEOMETRYGETCONSTDATA(geometry)

        _rpTeamD3D8UsingVertexShader = (skin != None and skin.boneData.numUsedBones <= _rpTeamD3D8MaxBonesHardwareSupported)

        _rpTeamD3D8UsingLocalSpace = (hierarchy.numNodes > _rpTeamD3D8MaxBonesHardwareSupported)
    else:
        _rpTeamD3D8UsingVertexShader = False
        _rpTeamD3D8UsingLocalSpace = True

    if _rpTeamD3D8UsingVertexShader:
        if _rpTeamShadowGetCurrentShadowData().playerClip != 0:
            privateData: "_rxD3D8SkinInstanceNodeData" = None
            meshHeader: "RpMeshHeader" = None
            geomFlags: "RwUInt32" = None
            resEntry: "RwResEntry" = None

            #
            # Use vertex shader

            privateData = self.privateData

            # If there ain't vertices, we cain't make packets...
            if geometry.numVertices <= 0:
                # Don't execute the rest of the pipeline
                RWRETURN(True)

            meshHeader = geometry.mesh

            # Early out if no meshes
            if meshHeader.numMeshes <= 0:
                # If the app wants to use plugin data to make packets, it
                # should use its own instancing function. If we have verts
                # here, we need meshes too in order to build a packet.
                RWRETURN(True)

            resEntry = geometry.repEntry

            # If the meshes have changed we should re-instance
            if resEntry:
                resEntryHeader: "RxD3D8ResEntryHeader" = None

                resEntryHeader = (resEntry + 1)
                if resEntryHeader.serialNumber != meshHeader.serialNum:
                    # Destroy resources to force reinstance
                    RwResourcesFreeResEntry(resEntry)
                    resEntry = None

            geomFlags = RpGeometryGetFlags(geometry)

            # Check to see if a resource entry already exists
            if not resEntry:
                resEntryPointer: "RwResEntry" = None
                owner: "void" = None

                meshHeader = geometry.mesh

                owner = geometry
                resEntryPointer = geometry.repEntry

                #
                # Create vertex buffers and instance
                resEntry = TeamD3D8SkinInstance(atomic, owner, resEntryPointer, meshHeader, hierarchy.numNodes)
                if not resEntry:
                    RWRETURN(False)

                # The geometry is up to date
                geometry.lockedSinceLastInst = 0
            else:
                # Update vertex shader pointers
                resEntryHeader: "RxD3D8ResEntryHeader" = None
                instancedData: "RxD3D8InstanceData" = None
                numMeshes: "RwInt32" = None

                resEntryHeader = (resEntry + 1)
                instancedData = (resEntryHeader + 1)

                numMeshes = resEntryHeader.numMeshes
                while numMeshes -= 1:
                    if RpMatFXMaterialGetEffects(instancedData.material) == rpMATFXEFFECTENVMAP:
                        instancedData.vertexShader = _rpTeamD3D8EnvMapSkinVertexShader
                    elif RpGeometryGetNumTexCoordSets(geometry) == 2:
                        instancedData.vertexShader = _rpTeamD3D8DualSkinVertexShader
                    else:
                        instancedData.vertexShader = _rpTeamD3D8SkinVertexShader

                    instancedData += 1

                # We have a resEntry so use it
                RwResourcesUseResEntry(resEntry)

            #
            # Set vertex shader constants
            TeamD3D8SetVertexShaderConstants(atomic, *RPSKINGEOMETRYGETCONSTDATA(geometry), hierarchy.numNodes)

            #
            # Render
            if privateData.renderCallback:
                privateData.renderCallback(resEntry, atomic, rpATOMIC, geomFlags)

            # #ifdef RWMETRICS
            # Now update our metrics statistics
            RWSRCGLOBAL(metrics).numVertices += RpGeometryGetNumVertices(geometry)
            RWSRCGLOBAL(metrics).numTriangles += RpGeometryGetNumTriangles(geometry)
            # #endif

        retVal = True
    else:
        skinAlignedMatrixArray: "RwMatrix" = None

        # store global matrix cache
        skinAlignedMatrixArray = _rpSkinGlobals.matrixCache.aligned

        # Trick to not calculate the matrix array again
        _rpSkinGlobals.platform.lastHierarchyUsed = hierarchy
        _rpSkinGlobals.platform.lastRenderFrame = RWSRCGLOBAL(renderFrame)

        # Force to use the already calculated matrix array
        _rpSkinGlobals.matrixCache.aligned = _rpTeamSkinGetCurrentMatrixCache()

        # normal skinning plugin function
        retVal = _rwSkinD3D8AtomicAllInOneNode(self, params)

        # restore global matrix cache
        _rpSkinGlobals.matrixCache.aligned = skinAlignedMatrixArray

    RWRETURN(retVal)

#
# TeamD3D8SkinnedRenderCallback
void: "static" = None
def TeamD3D8SkinnedRenderCallback(repEntry, object, type, flags):
    RWFUNCTION(RWSTRING("TeamD3D8SkinnedRenderCallback"))

    # Check if player is visible
    if _rpTeamShadowGetCurrentShadowData().playerClip != 0:
        resEntryHeader: "RxD3D8ResEntryHeader" = None
        instancedData: "RxD3D8InstanceData" = None
        lighting: "RwBool" = None
        forceBlack: "RwBool" = None
        vertexAlphaBlend: "RwBool" = None
        lastVertexBuffer: "void" = None
        numMeshes: "RwInt32" = None
        baseTexture: "RwTexture" = None
        color: "RwRGBA" = None

        # Enable clipping if needed
        RwD3D8SetRenderState(D3DRS_CLIPPING, (_rpTeamShadowGetCurrentShadowData().playerClip & 0x2) != 0)

        # Get the instanced data
        resEntryHeader = (repEntry + 1)
        instancedData = (resEntryHeader + 1)

        # Get lighting state
        RwD3D8GetRenderState(D3DRS_LIGHTING, lighting)

        if lighting or (flags & rxGEOMETRY_PRELIT) != 0 or (instancedData.vertexShader & D3DFVF_RESERVED0) != 0:
            forceBlack = False

            if flags & rxGEOMETRY_PRELIT:
                # Emmisive color from the vertex colors
                RwD3D8SetRenderState(D3DRS_COLORVERTEX, True)
                RwD3D8SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_COLOR1)
            else:
                # Emmisive color from material, set to black in the submit node
                RwD3D8SetRenderState(D3DRS_COLORVERTEX, False)
                RwD3D8SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_MATERIAL)
        else:
            forceBlack = True

            RwD3D8SetTexture(None, 0)

            RwD3D8SetRenderState(D3DRS_TEXTUREFACTOR, 0xff000000)

            RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

        # Get vertex alpha Blend state
        vertexAlphaBlend = _rwD3D8RenderStateIsVertexAlphaEnable()

        # Set Last vertex buffer to force the call
        lastVertexBuffer = (void *)0xffffffff

        #
        # Set the default Pixel shader
        RwD3D8SetPixelShader(0)

        #
        # Vertex shader
        RwD3D8SetVertexShader(instancedData.vertexShader)

        # Get the number of meshes
        numMeshes = resEntryHeader.numMeshes
        while numMeshes -= 1:
            color = *RpTeamMaterialGetPlayerColor(instancedData.material, _rpTeamPlayerGetCurrentPlayer())

            if (flags & (rxGEOMETRY_TEXTURED | rpGEOMETRYTEXTURED2)):
                baseTexture = RpTeamMaterialGetPlayerTexture(instancedData.material, _rpTeamPlayerGetCurrentPlayer())

                RwD3D8SetTexture(baseTexture, 0)

                if forceBlack:
                    # Only change the colorop, we need to use the texture alpha channel
                    RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
                    RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

            if instancedData.vertexAlpha or (0xFF != color.alpha):
                if not vertexAlphaBlend:
                    vertexAlphaBlend = True

                    _rwD3D8RenderStateVertexAlphaEnable(True)
            else:
                if vertexAlphaBlend:
                    vertexAlphaBlend = False

                    _rwD3D8RenderStateVertexAlphaEnable(False)

            # Set the stream source
            if lastVertexBuffer != instancedData.vertexBuffer:
                RwD3D8SetStreamSource(0, instancedData.vertexBuffer, instancedData.stride)

                lastVertexBuffer = instancedData.vertexBuffer

            # Check if using a vertex shader
            if not _rpTeamD3D8UsingVertexShader:
                if lighting:
                    if instancedData.vertexAlpha:
                        RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_COLOR1)
                    else:
                        RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_MATERIAL)

                    RwD3D8SetSurfaceProperties(color, instancedData.material.surfaceProps, (flags & rxGEOMETRY_MODULATE))
            else:
                oldColor: "RwRGBA" = None

                oldColor = instancedData.material.color

                instancedData.material.color = color

                _rpTeamD3D8SetVertexShaderMaterialColor(instancedData.material)

                instancedData.material.color = oldColor

            #
            # Render

            # Set the Index buffer
            RwD3D8SetIndices(instancedData.indexBuffer, instancedData.baseIndex)

            # Draw the indexed primitive
            RwD3D8DrawIndexedPrimitive(instancedData.primType, 0, instancedData.numVertices, 0, instancedData.numIndices)

            # Move onto the next instancedData
            instancedData += 1

        if forceBlack:
            RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
            RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    # Render the shadows
    # #if defined(TEAMSHADOWALLINONE)
    if not _rpTeamD3D8UsingVertexShader:
        _rwTeamD3D8SkinnedShadowsRenderCallback(repEntry, object, type, flags)
    # #endif

    RWRETURNVOID()

#
# _rxTeamD3D8AtomicLightingCallback
void
_rxTeamD3D8AtomicLightingCallback(void *object __RWUNUSED__)
    RWFUNCTION(RWSTRING("_rxTeamD3D8AtomicLightingCallback"))

    if TeamD3D8AmbientLightFound:
        RwD3D8SetRenderState(D3DRS_AMBIENT, 0xffffffff)

        RwD3D8SetRenderState(D3DRS_LIGHTING, True)
    else:
        RwD3D8SetRenderState(D3DRS_AMBIENT, 0)

        if TeamD3D8DirectionalLightFound:
            RwD3D8SetRenderState(D3DRS_LIGHTING, True)
        else:
            RwD3D8SetRenderState(D3DRS_LIGHTING, False)

    RWRETURNVOID()

#
# TeamSkinD3D8AtomicAllInOnePipelineInit
RwBool: "static" = None
def TeamSkinD3D8AtomicAllInOnePipelineInit(node):
    instanceData: "_rxD3D8SkinInstanceNodeData" = None

    RWFUNCTION(RWSTRING("TeamSkinD3D8AtomicAllInOnePipelineInit"))

    instanceData = node.privateData

    instanceData.renderCallback = TeamD3D8SkinnedRenderCallback

    instanceData.lightingCallback = _rxTeamD3D8AtomicLightingCallback

    RWRETURN(True)

#
# NodeDefinitionGetD3D8TeamSkinAtomicAllInOne returns a
# pointer to the \ref RxNodeDefinition associated with
# the Skin Atomic version of PowerPipe.
static RxNodeDefinition *
def NodeDefinitionGetD3D8TeamSkinAtomicAllInOne():
    _TeamSkinAtomicInstance_csl = "nodeTeamSkinAtomicAllInOne.csl"

    nodeD3D8SkinAtomicAllInOneCSL = [ /* */
    _TeamSkinAtomicInstance_csl, /* Name */
    { /* Nodemethods */
    _rxTeamD3D8SkinnedAtomicAllInOneNode, /* +nodebody -= 1 */
    None, /* +nodeinit -= 1 */
    None, /* +nodeterm -= 1 */
    TeamSkinD3D8AtomicAllInOnePipelineInit, /* +pipelinenodeinit -= 1 */
    None, /* +pipelineNodeTerm -= 1 */
    None, /* +pipelineNodeConfig -= 1 */
    None, /* +configMsgHandler -= 1 */
,
{ /* Io */
NUMCLUSTERSOFINTEREST, /* +NumClustersOfInterest -= 1 */
None, /* +ClustersOfInterest -= 1 */
None, /* +InputRequirements -= 1 */
NUMOUTPUTS, /* +NumOutputs -= 1 */
None /* +Outputs -= 1 */
,
len(_rxD3D8SkinInstanceNodeData),/* PipelineNodePrivateDataSize */
False, /* editable */
0 /* inPipes */

def RWFUNCTION(NodeDefinitionGetD3D8TeamSkinAtomicAllInOne): ...

def RWRETURN(nodeD3D8SkinAtomicAllInOneCSL): ...

static RxPipeline *
def TeamD3D8SkinnedPipelineCreate():
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("TeamD3D8SkinnedPipelineCreate"))

    pipe = RxPipelineCreate()

    if pipe:
        lpipe: "RxLockedPipe" = None

        pipe.pluginId = rwID_TEAMPLUGIN
        pipe.pluginData = TEAMD3D8PIPEID_SKINNED

        if (lpipe = RxPipelineLock(pipe)) != None:
            instanceNode: "RxNodeDefinition" = None

            #
            # Get the default instance node definition
            instanceNode = NodeDefinitionGetD3D8TeamSkinAtomicAllInOne()
            RWASSERT(None != instanceNode)

            lpipe = RxLockedPipeAddFragment(lpipe, None, instanceNode, None)

            lpipe = RxLockedPipeUnlock(lpipe)

            RWASSERT(pipe == lpipe)
            RWRETURN(pipe)

        RxPipelineDestroy(pipe)

        pipe = None

    RWRETURN(pipe)

RwBool
_rpTeamSkinCustomPipelineCreate(void)
    d3dCaps: "D3DCAPS8" = None
    pipe: "RxPipeline" = None

    RWFUNCTION(RWSTRING("_rpTeamSkinCustomPipelineCreate"))

    #
    # Check hardware support
    d3dCaps = RwD3D8GetCaps()
    if (d3dCaps.VertexShaderVersion & 0xffff) >= 0x0101 and d3dCaps.MaxVertexShaderConst >= 96:
        _rpTeamD3D8MaxBonesHardwareSupported = d3dCaps.MaxVertexShaderConst

        # substract view & projection matrix
        # substract ambient & directional light
        # substract material
        _rpTeamD3D8MaxBonesHardwareSupported -= 4 + 3 + 2

        _rpTeamD3D8MaxBonesHardwareSupported /= 3

        # Create vertex shaders
        if RwD3D8CreateVertexShader(SkinVertexShaderDecl, dwSkinshdrVertexShader, _rpTeamD3D8SkinVertexShader, 0) == False:
            _rpTeamD3D8MaxBonesHardwareSupported = 0
        elif RwD3D8CreateVertexShader(DualSkinVertexShaderDecl, dwDualskinshdrVertexShader, _rpTeamD3D8DualSkinVertexShader, 0) == False:
            _rpTeamD3D8MaxBonesHardwareSupported = 0
        elif RwD3D8CreateVertexShader(SkinVertexShaderDecl, dwEnvmapskinshdrVertexShader, _rpTeamD3D8EnvMapSkinVertexShader, 0) == False:
            _rpTeamD3D8MaxBonesHardwareSupported = 0
        elif RwD3D8CreateVertexShader(SkinVertexShaderDecl, dwSkinshdr_unlitVertexShader, _rpTeamD3D8UnlitSkinVertexShader, 0) == False:
            _rpTeamD3D8MaxBonesHardwareSupported = 0
        elif RwD3D8CreateVertexShader(SkinVertexShaderDecl, dwSkinshdr_unlit_nofogVertexShader, _rpTeamD3D8UnlitNoFogSkinVertexShader, 0) == False:
            _rpTeamD3D8MaxBonesHardwareSupported = 0
    else:
        _rpTeamD3D8MaxBonesHardwareSupported = 0

    # Create pipeline
    pipe = TeamD3D8SkinnedPipelineCreate()

    if pipe:
        TeamSkinedPipelineIndex = _rpTeamPipeAddPipeDefinition(pipe, None, None)

        _rpTeamD3D8SetRenderPipeline(pipe, TEAMD3D8PIPEID_SKINNED)

        RWRETURN(True)

    RWRETURN(False)

void
_rpTeamSkinCustomPipelineDestroy(void)
    RWFUNCTION(RWSTRING("_rpTeamSkinCustomPipelineDestroy"))

    RWASSERT(TEAMPIPENULL != TeamSkinedPipelineIndex)

    _rpTeamPipeRemovePipeDefinition(TeamSkinedPipelineIndex)
    TeamSkinedPipelineIndex = TEAMPIPENULL

    _rpTeamD3D8SetRenderPipeline(None, TEAMD3D8PIPEID_SKINNED)

    # Destroy aux memory
    if _rpTeamD3D8TransposedMatrix != None:
        RwFree(_rpTeamD3D8TransposedMatrix)
        _rpTeamD3D8TransposedMatrix = None
    _rpTeamD3D8MaxTransposedMatrix = 0

    # Destroy vertex shaders
    if _rpTeamD3D8MaxBonesHardwareSupported > 0:
        RwD3D8DeleteVertexShader(_rpTeamD3D8UnlitNoFogSkinVertexShader)
        RwD3D8DeleteVertexShader(_rpTeamD3D8UnlitSkinVertexShader)

        RwD3D8DeleteVertexShader(_rpTeamD3D8SkinVertexShader)
        RwD3D8DeleteVertexShader(_rpTeamD3D8DualSkinVertexShader)
        RwD3D8DeleteVertexShader(_rpTeamD3D8EnvMapSkinVertexShader)

        _rpTeamD3D8MaxBonesHardwareSupported = 0

    RWRETURNVOID()

RxPipeline *
_rpTeamSkinGetCustomPipeline(void)
    RWFUNCTION(RWSTRING("_rpTeamSkinGetCustomPipeline"))
    RWRETURN(_rpTeamPipeGetPipeline(TeamSkinedPipelineIndex))

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================
RwMatrix *
_rpTeamSkinMatBlendUpdating( RpSkin *skin, RwFrame *frame, RpHAnimHierarchy *hierarchy, RwMatrix *matrixArray )
    RWFUNCTION(RWSTRING("_rpTeamSkinMatBlendUpdating"))

    if None != hierarchy:
        i: "RwInt32" = None
        skinToBone: "RwMatrix" = None

        inverseAtomicLTM: "RwMatrix" = None
        temmatrix: "RwMatrix" = None

        # Get the bone information.
        skinToBone = RpSkinGetSkinToBoneMatrices(skin)
        RWASSERT(None != skinToBone)

        if hierarchy.numNodes <= _rpTeamD3D8MaxBonesHardwareSupported:
            _rpTeamD3D8MatrixTransposed3Rows *matrixArrayTransposed =
            matrixArray

            # Vertex shader is working on world space
            if hierarchy.flags & rpHANIMHIERARCHYNOMATRICES:

                for i in range(0, hierarchy.numNodes):
                    const RwMatrix *ltm =
                    RwFrameGetLTM(hierarchy.pNodeInfo[i].pFrame)

                    RWASSERT(None != ltm)

                    TeamD3D8MatrixMultiplyTranspose3Rows( matrixArrayTransposed[i], skinToBone[i], ltm )
            elif hierarchy.flags & rpHANIMHIERARCHYLOCALSPACEMATRICES:
                const RwMatrix *localToWorld =
                RwFrameGetLTM(frame)

                temmatrix: "RwMatrix" = None

                for i in range(0, hierarchy.numNodes):
                    RwMatrixMultiply( temmatrix, skinToBone[i], &(hierarchy.pMatrixArray[i]) )

                    TeamD3D8MatrixMultiplyTranspose3Rows( matrixArrayTransposed[i], temmatrix, localToWorld )
            else:
                for i in range(0, hierarchy.numNodes):
                    TeamD3D8MatrixMultiplyTranspose3Rows( matrixArrayTransposed[i], skinToBone[i], &(hierarchy.pMatrixArray[i]) )
        else:
            # #if !defined(NOASM) && !defined(NOSSEASM)
            if _rwIntelSSEsupported():
                if hierarchy.flags & rpHANIMHIERARCHYNOMATRICES:
                    ltm = RwFrameGetLTM(frame)
                    RWASSERT(None != ltm)

                    RwMatrixInvert(inverseAtomicLTM, ltm)

                    for i in range(0, hierarchy.numNodes):
                        const RwMatrix *ltm =
                        RwFrameGetLTM(hierarchy.pNodeInfo[i].pFrame)
                        RWASSERT(None != ltm)

                        RwMatrixMultiply( temmatrix, skinToBone[i], ltm )

                        RwMatrixMultiply( matrixArray[i], temmatrix, inverseAtomicLTM )
                elif hierarchy.flags & rpHANIMHIERARCHYLOCALSPACEMATRICES:
                    for i in range(0, hierarchy.numNodes):
                        RwMatrixMultiply( matrixArray[i], skinToBone[i], &(hierarchy.pMatrixArray[i]) )
                else:
                    ltm = RwFrameGetLTM(frame)
                    RWASSERT(None != ltm)

                    RwMatrixInvert(inverseAtomicLTM, ltm)

                    for i in range(0, hierarchy.numNodes):
                        RwMatrixMultiply( temmatrix, skinToBone[i], &(hierarchy.pMatrixArray[i]) )

                        RwMatrixMultiply( matrixArray[i], temmatrix, inverseAtomicLTM )

                for i in range(0, hierarchy.numNodes):
                    matrixArray[i].flags=0
                    matrixArray[i].pad1=0
                    matrixArray[i].pad2=0
                    matrixArray[i].pad3=0
        else:
            pass  # TODO(snake): port the rest of this
            # #endif /* !defined(NOASM) && !defined(NOSSEASM) */
        if True:  # scoped block (python does not have those, so here is an if)
            _rwD3D8MatrixTransposed *matrixArrayTransposed =
            matrixArray

            _rpTeamD3D8UsingTransposedMatrix = True

            if hierarchy.flags & rpHANIMHIERARCHYNOMATRICES:
                ltm = RwFrameGetLTM(frame)
                RWASSERT(None != ltm)

                RwMatrixInvert(inverseAtomicLTM, ltm)

                for i in range(0, hierarchy.numNodes):
                    const RwMatrix *ltm =
                    RwFrameGetLTM(hierarchy.pNodeInfo[i].pFrame)
                    RWASSERT(None != ltm)

                    RwMatrixMultiply( temmatrix, skinToBone[i], ltm )

                    _rwD3D8MatrixMultiplyTranspose(matrixArrayTransposed[i], temmatrix, inverseAtomicLTM )
            elif hierarchy.flags & rpHANIMHIERARCHYLOCALSPACEMATRICES:
                for i in range(0, hierarchy.numNodes):
                    _rwD3D8MatrixMultiplyTranspose( matrixArrayTransposed[i], skinToBone[i], &(hierarchy.pMatrixArray[i]) )
            else:
                ltm = RwFrameGetLTM(frame)
                RWASSERT(None != ltm)

                RwMatrixInvert(inverseAtomicLTM, ltm)

                for i in range(0, hierarchy.numNodes):
                    RwMatrixMultiply( temmatrix, skinToBone[i], &(hierarchy.pMatrixArray[i]) )

                    _rwD3D8MatrixMultiplyTranspose(matrixArrayTransposed[i], temmatrix, inverseAtomicLTM )

    RWRETURN(matrixArray)

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
