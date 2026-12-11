# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfxtoon/d3d8/skind3d8.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfxtoon/d3d8/skind3d8.c` (2240 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

from rpskin import *  # noqa: F403 (it is fine)

from skin import *  # noqa: F403 (it is fine)

from x86matbl import *  # noqa: F403 (it is fine)

# #if !defined(NOSSEASM)  (preprocessor? i barely know her)
from ssematbl import *  # noqa: F403 (it is fine)
# #endif

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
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

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

FLOATASINT = lambda f: (*((const RwInt32 *)&(f)))

MATRIXPROCESSX = lambda m, o, w: None
( ( (m.right_x * o.x) + \ (m.up_x * o.y) + \ (m.at_x * o.z) + \ (m.pos_x) ) * w )

MATRIXPROCESSY = lambda m, o, w: None
( ( (m.right_y * o.x) + \ (m.up_y * o.y) + \ (m.at_y * o.z) + \ (m.pos_y) ) * w )

MATRIXPROCESSZ = lambda m, o, w: None
( ( (m.right_z * o.x) + \ (m.up_z * o.y) + \ (m.at_z * o.z) + \ (m.pos_z) ) * w )

MATRIXPROCESSXNOW = lambda m, o: None
( (m.right_x * o.x) + \ (m.up_x * o.y) + \ (m.at_x * o.z) + \ (m.pos_x) )

MATRIXPROCESSYNOW = lambda m, o: None
( (m.right_y * o.x) + \ (m.up_y * o.y) + \ (m.at_y * o.z) + \ (m.pos_y) )

MATRIXPROCESSZNOW = lambda m, o: None
( (m.right_z * o.x) + \ (m.up_z * o.y) + \ (m.at_z * o.z) + \ (m.pos_z) )

MATRIXSKIN = lambda v, m, o, w: None
MACRO_START \
{ \
v.x = MATRIXPROCESSX( m, o, w ); \
v.y = MATRIXPROCESSY( m, o, w ); \
v.z = MATRIXPROCESSZ( m, o, w ); \
\
MACRO_STOP

MATRIXSKINNOW = lambda v, m, o: None
MACRO_START \
{ \
v.x = MATRIXPROCESSXNOW( m, o ); \
v.y = MATRIXPROCESSYNOW( m, o ); \
v.z = MATRIXPROCESSZNOW( m, o ); \
\
MACRO_STOP

MATRIXPLUSSKIN = lambda v, m, o, w: None
MACRO_START \
{ \
v.x += MATRIXPROCESSX( m, o, w ); \
v.y += MATRIXPROCESSY( m, o, w ); \
v.z += MATRIXPROCESSZ( m, o, w ); \
\
MACRO_STOP

MATRIXENDPLUSSKIN = lambda fv, v, m, o, w: None
MACRO_START \
{ \
fv.x = v.x + MATRIXPROCESSX( m, o, w ); \
fv.y = v.y + MATRIXPROCESSY( m, o, w ); \
fv.z = v.z + MATRIXPROCESSZ( m, o, w ); \
\
MACRO_STOP

MATRIXNORMALPROCESSX = lambda m, o, w: None
( ( (m.right_x * o.x) + \ (m.up_x * o.y) + \ (m.at_x * o.z) ) * w )

MATRIXNORMALPROCESSY = lambda m, o, w: None
( ( (m.right_y * o.x) + \ (m.up_y * o.y) + \ (m.at_y * o.z) ) * w )

MATRIXNORMALPROCESSZ = lambda m, o, w: None
( ( (m.right_z * o.x) + \ (m.up_z * o.y) + \ (m.at_z * o.z) ) * w )

MATRIXNORMALPROCESSXNOW = lambda m, o: None
( (m.right_x * o.x) + \ (m.up_x * o.y) + \ (m.at_x * o.z) )

MATRIXNORMALPROCESSYNOW = lambda m, o: None
( (m.right_y * o.x) + \ (m.up_y * o.y) + \ (m.at_y * o.z) )

MATRIXNORMALPROCESSZNOW = lambda m, o: None
( (m.right_z * o.x) + \ (m.up_z * o.y) + \ (m.at_z * o.z) )

MATRIXNORMALSKIN = lambda n, m, o, w: None
MACRO_START \
{ \
n.x = MATRIXNORMALPROCESSX( m, o, w ); \
n.y = MATRIXNORMALPROCESSY( m, o, w ); \
n.z = MATRIXNORMALPROCESSZ( m, o, w ); \
\
MACRO_STOP

MATRIXNORMALSKINNOW = lambda n, m, o: None
MACRO_START \
{ \
n.x = MATRIXNORMALPROCESSXNOW( m, o ); \
n.y = MATRIXNORMALPROCESSYNOW( m, o ); \
n.z = MATRIXNORMALPROCESSZNOW( m, o ); \
\
MACRO_STOP

MATRIXNORMALPLUSSKIN = lambda n, m, o, w: None
MACRO_START \
{ \
n.x += MATRIXNORMALPROCESSX( m, o, w ); \
n.y += MATRIXNORMALPROCESSY( m, o, w ); \
n.z += MATRIXNORMALPROCESSZ( m, o, w ); \
\
MACRO_STOP

MATRIXNORMALENDPLUSSKIN = lambda nf, n, m, o, w: None
MACRO_START \
{ \
nf.x = n.x + MATRIXNORMALPROCESSX( m, o, w ); \
nf.y = n.y + MATRIXNORMALPROCESSY( m, o, w ); \
nf.z = n.z + MATRIXNORMALPROCESSZ( m, o, w ); \
\
MACRO_STOP

# ===========================================================================
# --- Local Types -----------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================
SkinGlobals _rpSkinGlobals =
    0,
    0,
    0,
    0,
    None,
    { /* SkinGlobalPlatform platform */
        None, /* rpSKIND3D8PIPELINEGENERIC */
        None, /* rpSKIND3D8PIPELINEMATFX */
        None, /* rpSKIND3D8PIPELINETOON */
        None, /* rpSKIND3D8PIPELINEMATFXTOON */
    ,
    None, /* Last hierarchy used */
    0, /* Last render frame */
    None, /* Last frame used */
    False, /* Hardware T&L */
    False /* Hardware VS */
,
None

One = 1.
Zero = 0.

# ===========================================================================
# --- Local Defines ---------------------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Local functions -------------------------------------------------------*
# ===========================================================================

#
# _rwD3D8MatrixMultiplyTranspose
#
# On entry   : Dest matrix pointer, two source matrix pointers
# On exit    : Matrix pointer contains transposed result
void
_rwD3D8MatrixMultiplyTranspose(_rwD3D8MatrixTransposed *dstMat, const RwMatrix *matA, const RwMatrix *matB)
    RWFUNCTION(RWSTRING("_rwD3D8MatrixMultiplyTranspose"))
    RWASSERT(dstMat)
    RWASSERT(matA)
    RWASSERT(matB)

    # Multiply out right
    dstMat.right_x =
    (matA.right.x * matB.right.x) +
    (matA.right.y * matB.up.x) + (matA.right.z * matB.at.x)
    dstMat.right_y =
    (matA.right.x * matB.right.y) +
    (matA.right.y * matB.up.y) + (matA.right.z * matB.at.y)
    dstMat.right_z =
    (matA.right.x * matB.right.z) +
    (matA.right.y * matB.up.z) + (matA.right.z * matB.at.z)

    # Then up
    dstMat.up_x =
    (matA.up.x * matB.right.x) +
    (matA.up.y * matB.up.x) + (matA.up.z * matB.at.x)
    dstMat.up_y =
    (matA.up.x * matB.right.y) +
    (matA.up.y * matB.up.y) + (matA.up.z * matB.at.y)
    dstMat.up_z =
    (matA.up.x * matB.right.z) +
    (matA.up.y * matB.up.z) + (matA.up.z * matB.at.z)

    # Then at
    dstMat.at_x =
    (matA.at.x * matB.right.x) +
    (matA.at.y * matB.up.x) + (matA.at.z * matB.at.x)
    dstMat.at_y =
    (matA.at.x * matB.right.y) +
    (matA.at.y * matB.up.y) + (matA.at.z * matB.at.y)
    dstMat.at_z =
    (matA.at.x * matB.right.z) +
    (matA.at.y * matB.up.z) + (matA.at.z * matB.at.z)

    # Then pos - this is different because there is an extra add
    # (implicit 1 (one) in bottom right of matrix)
    dstMat.pos_x =
    (matA.pos.x * matB.right.x) +
    (matA.pos.y * matB.up.x) +
    (matA.pos.z * matB.at.x) + ( /* (1*) */ matB.pos.x)
    dstMat.pos_y =
    (matA.pos.x * matB.right.y) +
    (matA.pos.y * matB.up.y) +
    (matA.pos.z * matB.at.y) + ( /* (1*) */ matB.pos.y)
    dstMat.pos_z =
    (matA.pos.x * matB.right.z) +
    (matA.pos.y * matB.up.z) +
    (matA.pos.z * matB.at.z) + ( /* (1*) */ matB.pos.z)

    # And that's all folks
    RWRETURNVOID()

#
# _rwD3D8MatrixCopyTranspose
void
_rwD3D8MatrixCopyTranspose(_rwD3D8MatrixTransposed *dstMat, const RwMatrix *mat)
    RWFUNCTION(RWSTRING("_rwD3D8MatrixCopyTranspose"))
    RWASSERT(dstMat)
    RWASSERT(mat)

    dstMat.right_x = mat.right.x
    dstMat.right_y = mat.right.y
    dstMat.right_z = mat.right.z

    dstMat.up_x = mat.up.x
    dstMat.up_y = mat.up.y
    dstMat.up_z = mat.up.z

    dstMat.at_x = mat.at.x
    dstMat.at_y = mat.at.y
    dstMat.at_z = mat.at.z

    dstMat.pos_x = mat.pos.x
    dstMat.pos_y = mat.pos.y
    dstMat.pos_z = mat.pos.z

    RWRETURNVOID()

#
# D3D8SkinPrepareAtomicMatrixTransposed
#
# Purpose: Setup matrices for skinning.
#
# On entry: atomic    - Pointer to RpAtomic containing geometry data
# skin      - Pointer to RpSkin containing bones and weights data
# hierarchy - Pointer to RpHAnimHierarchy
# On exit : Pointer to RwMatrix, which is the base of the array of skinning matrices
# or NULL if there is no skinning data.
void: "static" = None
def D3D8SkinPrepareAtomicMatrixTransposed(atomic, skin, hierarchy):
    matrixArray = None

    RWFUNCTION(RWSTRING("D3D8SkinPrepareAtomicMatrixTransposed"))
    RWASSERT(atomic)

    if None != hierarchy:
        i: "RwInt32" = None
        skinToBone: "RwMatrix" = None

        inverseAtomicLTM: "RwMatrix" = None
        temmatrix: "RwMatrix" = None

        matrixArray = _rpSkinGlobals.matrixCache.aligned

        # Get the bone information.
        skinToBone = RpSkinGetSkinToBoneMatrices(skin)
        RWASSERT(None != skinToBone)

        if hierarchy.flags & rpHANIMHIERARCHYNOMATRICES:
            RwMatrixInvert(inverseAtomicLTM, RwFrameGetLTM(RpAtomicGetFrame(atomic)))

            for i in range(0, hierarchy.numNodes):
                const RwMatrix *ltm =
                RwFrameGetLTM(hierarchy.pNodeInfo[i].pFrame)
                RWASSERT(None != ltm)

                RwMatrixMultiply( temmatrix, skinToBone[i], ltm )

                _rwD3D8MatrixMultiplyTranspose(matrixArray[i], temmatrix, inverseAtomicLTM )
        elif hierarchy.flags & rpHANIMHIERARCHYLOCALSPACEMATRICES:
            for i in range(0, hierarchy.numNodes):
                _rwD3D8MatrixMultiplyTranspose( matrixArray[i], skinToBone[i], &(hierarchy.pMatrixArray[i]) )
        else:
            RwMatrixInvert(inverseAtomicLTM, RwFrameGetLTM(RpAtomicGetFrame(atomic)))

            for i in range(0, hierarchy.numNodes):
                RwMatrixMultiply( temmatrix, skinToBone[i], &(hierarchy.pMatrixArray[i]) )

                _rwD3D8MatrixMultiplyTranspose(matrixArray[i], temmatrix, inverseAtomicLTM )

    RWRETURNVOID()

#
# D3D8SkinGenericMatrixBlend
#
# Purpose: Generic skin matrix blending
#
# Inputs :   pSkin->totalVertices        number of vertices
# pSkin->pMatrixWeightsMap    array of matrix weights
# pSkin->pMatrixIndexMap      array of matrix indices
# pMatrixArray                array of matrices
# pVertices                   array of vertices to write to
# pOriginalVertices           array of vertices to read from
# pNormals                    array of normals to write to
# pOriginalNormals            array of normals to read from
#
# Outputs:   Nothing
#
void: "static" = None
def D3D8SkinGenericMatrixBlend(numVertices, matrixWeightsMap, matrixIndexMap, matrixArray, vertices, originalVertices, normals, originalNormals, stride):
    RwV3d vertex, normal
    i = 0

    RWFUNCTION(RWSTRING("D3D8SkinGenericMatrixBlend"))

    for i in range(0, numVertices):
        matrixWeights = &(matrixWeightsMap[i])
        matrixIndicesTemp = matrixIndexMap[i]
        matrix = &matrixArray[matrixIndicesTemp & 0xFF]

        # Hideously slow matrix operations follow...
        if FLOATASINT(matrixWeights.w0) >= FLOATASINT(One):
            MATRIXSKINNOW( (vertices), matrix, originalVertices )

            vertices += stride
            originalVertices += 1

            if None != normals:
                MATRIXNORMALSKINNOW( (normals), matrix, originalNormals )

                normals += stride
                originalNormals += 1
        else:
            MATRIXSKIN( (vertex), matrix, originalVertices, matrixWeights.w0 )

            if None != originalNormals:
                MATRIXNORMALSKIN( (normal), matrix, originalNormals, matrixWeights.w0 )

            matrix = matrixArray[(matrixIndicesTemp >> 8) & 0xFF]

            MATRIXPLUSSKIN( (vertex), matrix, originalVertices, matrixWeights.w1 )

            if None != originalNormals:
                MATRIXNORMALPLUSSKIN( (normal), matrix, originalNormals, matrixWeights.w1 )

            if FLOATASINT(matrixWeights.w2) > 0:
                matrix = matrixArray[(matrixIndicesTemp >> 16) & 0xFF]

                MATRIXPLUSSKIN( (vertex), matrix, originalVertices, matrixWeights.w2 )

                if None != originalNormals:
                    MATRIXNORMALPLUSSKIN( (normal), matrix, originalNormals, matrixWeights.w2 )

                if FLOATASINT(matrixWeights.w3) > 0:
                    matrix = matrixArray[(matrixIndicesTemp >> 24) & 0xFF]

                    MATRIXPLUSSKIN( (vertex), matrix, originalVertices, matrixWeights.w3 )

                    if None != originalNormals:
                        MATRIXNORMALPLUSSKIN( (normal), matrix, originalNormals, matrixWeights.w3 )

            *(vertices) = vertex
            vertices += stride
            originalVertices += 1

            if None != normals:
                *(normals) = normal
                normals += stride
                originalNormals += 1

    RWRETURNVOID()

#
# D3D8SkinGenericMatrixBlend1Weight
#
# Purpose: Generic skin matrix blending
#
# Inputs :   pSkin->totalVertices        number of vertices
# pSkin->pMatrixIndexMap      array of matrix indices
# pMatrixArray                array of matrices
# pVertices                   array of vertices to write to
# pOriginalVertices           array of vertices to read from
# pNormals                    array of normals to write to
# pOriginalNormals            array of normals to read from
#
# Outputs:   Nothing
#
void: "static" = None
def D3D8SkinGenericMatrixBlend1Weight(numVertices, matrixIndexMap, matrixArray, vertices, originalVertices, normals, originalNormals, stride):
    RWFUNCTION(RWSTRING("D3D8SkinGenericMatrixBlend1Weight"))

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        matrixIndicesTemp = *matrixIndexMap += 1
        matrix = &matrixArray[matrixIndicesTemp & 0xFF]

        MATRIXSKINNOW( (vertices), matrix, originalVertices )

        vertices += stride
        originalVertices += 1

        if None != normals:
            MATRIXNORMALSKINNOW( (normals), matrix, originalNormals )

            normals += stride
            originalNormals += 1
    while numVertices -= 1:

        RWRETURNVOID()

#
# D3D8SkinGenericMatrixBlend1Matrix
#
# Purpose: Generic skin matrix blending
#
# Inputs :   pSkin->totalVertices        number of vertices
# pMatrixArray                array of matrices
# pVertices                   array of vertices to write to
# pOriginalVertices           array of vertices to read from
# pNormals                    array of normals to write to
# pOriginalNormals            array of normals to read from
#
# Outputs:   Nothing
#
void: "static" = None
def D3D8SkinGenericMatrixBlend1Matrix(numVertices, matrix, vertices, originalVertices, normals, originalNormals, stride):
    RWFUNCTION(RWSTRING("D3D8SkinGenericMatrixBlend1Matrix"))

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        MATRIXSKINNOW( (vertices), matrix, originalVertices )

        vertices += stride
        originalVertices += 1

        if None != normals:
            MATRIXNORMALSKINNOW( (normals), matrix, originalNormals )

            normals += stride
            originalNormals += 1
    while numVertices -= 1:

        RWRETURNVOID()

#
# D3D8SkinGenericMatrixBlend2Weights
#
# Purpose: Generic skin matrix blending
#
# Inputs :   pSkin->totalVertices        number of vertices
# pSkin->pMatrixWeightsMap    array of matrix weights
# pSkin->pMatrixIndexMap      array of matrix indices
# pMatrixArray                array of matrices
# pVertices                   array of vertices to write to
# pOriginalVertices           array of vertices to read from
# pNormals                    array of normals to write to
# pOriginalNormals            array of normals to read from
#
# Outputs:   Nothing
#
void: "static" = None
def D3D8SkinGenericMatrixBlend2Weights(numVertices, matrixWeightsMap, matrixIndexMap, matrixArray, vertices, originalVertices, normals, originalNormals, stride):
    RwV3d vertex, normal
    i = 0

    RWFUNCTION(RWSTRING("D3D8SkinGenericMatrixBlend2Weights"))

    for i in range(0, numVertices):
        matrixWeights = &(matrixWeightsMap[i])
        matrixIndicesTemp = matrixIndexMap[i]
        matrix1 = &matrixArray[matrixIndicesTemp & 0xFF]
        matrix2 = &matrixArray[(matrixIndicesTemp >> 8) & 0xFF]

        # Hideously slow matrix operations follow...
        if FLOATASINT(matrixWeights.w0) >= FLOATASINT(One):
            MATRIXSKINNOW( (vertices), matrix1, originalVertices )

            vertices += stride
            originalVertices += 1

            if None != normals:
                MATRIXNORMALSKINNOW( (normals), matrix1, originalNormals )

                normals += stride
                originalNormals += 1
        else:
            MATRIXSKIN( (vertex), matrix1, originalVertices, matrixWeights.w0 )

            if None != originalNormals:
                MATRIXNORMALSKIN( (normal), matrix1, originalNormals, matrixWeights.w0 )

            MATRIXENDPLUSSKIN( (vertices), (vertex), matrix2, originalVertices, matrixWeights.w1 )

            vertices += stride
            originalVertices += 1

            if None != originalNormals:
                MATRIXNORMALENDPLUSSKIN( (normals), (normal), matrix2, originalNormals, matrixWeights.w1 )
                normals += stride
                originalNormals += 1

    RWRETURNVOID()

#
# D3D8SkinDestroyVertexBuffer
# Destroy all the buffer memory
# Inputs :
# Outputs :
void: "static" = None
def D3D8SkinDestroyVertexBuffer(repEntry):
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    vertexBuffer: "LPDIRECT3DVERTEXBUFFER8" = None
    numMeshes: "RwUInt32" = None
    fvf: "RwUInt32" = None
    stride: "RwUInt32" = None
    numVertices: "RwUInt32" = None
    baseIndex: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D8SkinDestroyVertexBuffer"))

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
        _rxD3D8VertexBufferManagerDestroy(fvf, stride * numVertices, vertexBuffer, baseIndex)

    RWRETURNVOID()

#
# _rxD3D8SkinAtomicCreateVertexBuffer
#
# Purpose:   Just create the vertex buffer
# On entry:
# On exit :
RwBool: "static" = None
_rxD3D8SkinAtomicCreateVertexBuffer(const RpAtomic *atomic, RxD3D8ResEntryHeader *resEntryHeader, RwBool hasHierarchy)
    geometry: "RpGeometry" = None
    flags: "RpGeometryFlag" = None
    stride: "RwUInt32" = None
    fvf: "RwUInt32" = None
    vbSize: "RwUInt32" = None
    vertexBuffer: "LPDIRECT3DVERTEXBUFFER8" = None
    baseIndex: "RwUInt32" = None
    instancedData: "RxD3D8InstanceData" = None
    numMeshes: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rxD3D8SkinAtomicCreateVertexBuffer"))

    geometry = RpAtomicGetGeometry(atomic)

    flags = RpGeometryGetFlags(geometry)

    #
    # Calculate the stride of the vertex
    # Positions
    stride = len(RwV3d)
    fvf = D3DFVF_XYZ

    # Normals
    if flags & rxGEOMETRY_NORMALS:
        stride += len(RwV3d)
        fvf |= D3DFVF_NORMAL

    # Pre-lighting
    if flags & rxGEOMETRY_PRELIT:
        stride += len(RwRGBA)
        fvf |= D3DFVF_DIFFUSE

    # Texture coordinates
    match RpGeometryGetNumTexCoordSets(geometry):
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

    #
    # Create the vertex buffer
    vbSize = stride * geometry.numVertices

    if hasHierarchy == False or _rwD3D8SkinNeedsAManagedVertexBuffer(atomic, resEntryHeader):
        if False == _rxD3D8VertexBufferManagerCreate(fvf, vbSize, (void **)&vertexBuffer, baseIndex):
            RWRETURN(False)
    else:
        # We will use dynamic locks
        vertexBuffer = None
        baseIndex = 0

    # Get the first instanced data structures
    instancedData = (resEntryHeader + 1)

    # Get the number of meshes
    numMeshes = resEntryHeader.numMeshes

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        instancedData.stride = stride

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
# _rxD3D8SkinGeometryInstanceStaticInfo
#
# Purpose:   Fill the vertex buffer with the static info: texcoords and prelit
# On entry:
# On exit :
void: "static" = None
_rxD3D8SkinGeometryInstanceStaticInfo(const RpGeometry *geometry, RxD3D8ResEntryHeader *resEntryHeader, RwUInt8 *vertexData)
    numTextureCoords: "RwUInt32" = None
    instancedData: "RxD3D8InstanceData" = None

    RWFUNCTION(RWSTRING("_rxD3D8SkinGeometryInstanceStaticInfo"))

    # Get the first instanced data structures
    instancedData = (resEntryHeader + 1)

    # Get number of texture coordinates
    numTextureCoords = RpGeometryGetNumTexCoordSets(geometry)

    # Texture coordinates
    if numTextureCoords:
        stride = instancedData.stride
        offset: "RwUInt32" = None
        vertexBuffer: "RwUInt8" = None
        numVertices: "RwUInt32" = None
        n: "RwUInt32" = None

        offset = len(RwV3d)

        if rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry):
            offset += len(RwV3d)

        if rpGEOMETRYPRELIT & RpGeometryGetFlags(geometry):
            offset += len(RwRGBA)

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

    #
    # PreLight need to be done per mesh
    if rpGEOMETRYPRELIT & RpGeometryGetFlags(geometry):
        # Get the number of meshes
        numMeshes = resEntryHeader.numMeshes

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            stride = instancedData.stride
            offset: "RwInt32" = None
            color: "RwRGBA" = None
            matColor: "RwRGBA" = None
            alpha: "RwInt32" = None
            vertexBuffer: "RwUInt8" = None
            numVertices: "RwUInt32" = None

            offset = len(RwV3d)

            if rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry):
                offset += len(RwV3d)

            color = (((geometry.preLitLum[instancedData.minVert])))
            matColor = RpMaterialGetColor(instancedData.material)

            vertexBuffer = vertexData + offset + (instancedData.minVert * stride)
            numVertices = instancedData.numVertices

            alpha = 0xff

            if (rpGEOMETRYMODULATEMATERIALCOLOR & RpGeometryGetFlags(geometry)) and (*(matColor) != 0xffffffff):
                while numVertices -= 1:
                    *(vertexBuffer) =
                    (((color.alpha * (matColor.alpha + 1)) & 0xff00) << (24-8)) |
                    (((color.red * (matColor.red + 1)) & 0xff00) << (16-8)) |
                    (((color.green * (matColor.green + 1)) & 0xff00) << (8-8)) |
                    ((color.blue * (matColor.blue + 1)) >> 8)

                    # Does the pre-light contain alpha
                    alpha &= color.alpha

                    vertexBuffer += stride
                    color += 1
            else:
                while numVertices -= 1:
                    # Does the pre-light contain alpha
                    alpha &= color.alpha

                    *(vertexBuffer) = ((color.alpha << 24) |
                    (color.red << 16) |
                    (color.green << 8) |
                    (color.blue))

                    vertexBuffer += stride
                    color += 1

            instancedData.vertexAlpha = (alpha != 0xff)

            instancedData += 1
        while numMeshes -= 1:
            pass  # TODO(snake): port the rest of this

        RWRETURNVOID()

#
# _rxD3D8SkinAtomicInstance
#
# Purpose:   Fill the vertex buffer
# On entry:
# On exit :
RwBool: "static" = None
_rxD3D8SkinAtomicInstance(const RpAtomic *atomic, RxD3D8ResEntryHeader *resEntryHeader, RwBool hasHierarchy)
    geometry: "RpGeometry" = None
    instancedData: "RxD3D8InstanceData" = None

    RWFUNCTION(RWSTRING("_rxD3D8SkinAtomicInstance"))

    # Create vertex buffer
    _rxD3D8SkinAtomicCreateVertexBuffer(atomic, resEntryHeader, hasHierarchy)

    geometry = RpAtomicGetGeometry(atomic)

    # Get the first instanced data structures
    instancedData = (resEntryHeader + 1)

    if instancedData.managed:
        stride = instancedData.stride
        vertexData: "RwUInt8" = None

        #
        # Fill static information of the vertex buffer
        if SUCCEEDED(IDirect3DVertexBuffer8_Lock(instancedData.vertexBuffer, (instancedData.baseIndex - instancedData.minVert) * stride, geometry.numVertices * stride, vertexData, D3DLOCK_NOSYSLOCK)):
            numVertices: "RwUInt32" = None
            vertexBuffer: "RwUInt8" = None
            pos: "RwV3d" = None

            # Positions
            pos = geometry.morphTarget[0].verts

            vertexBuffer = vertexData
            numVertices = geometry.numVertices
            while numVertices -= 1:
                *(vertexBuffer) = *pos
                vertexBuffer += stride
                pos += 1

            # Normals
            if rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry):
                offset: "RwUInt32" = None
                normal: "RwV3d" = None

                offset = len(RwV3d)

                normal = ((geometry.morphTarget[0].normals))

                vertexBuffer = vertexData + offset
                numVertices = geometry.numVertices
                while numVertices -= 1:
                    *(vertexBuffer) = *normal
                    vertexBuffer += stride
                    normal += 1

            _rxD3D8SkinGeometryInstanceStaticInfo(geometry, resEntryHeader, vertexData)

            IDirect3DVertexBuffer8_Unlock(instancedData.vertexBuffer)

    RWRETURN(True)

#
# - SkinMatBlendAtomicRender
#
# - Matrix blending Atomic render function - performs weighted transform of
# an atomic's vertices according to the attached RpSkin data.
#
# - If NOASM=0 then an Intel x86 assembler function is used for matrix blending.
# Otherwise...
#
# - Inputs :   RpAtomic *    A pointer to the atomic.
# - Outputs:   RwBool        TRUE if the atomic has a skin, a hierarchy an
# everything works right
void: "static" = None
def SkinMatBlendAtomicRender(atomic):
    geometry: "RpGeometry" = None
    skin: "RpSkin" = None

    RWFUNCTION(RWSTRING("SkinMatBlendAtomicRender"))
    RWASSERT(None != atomic)

    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT(None != geometry)

    skin = *RPSKINGEOMETRYGETDATA(geometry)

    if None != skin:
        hierarchy: "RpHAnimHierarchy" = None

        # Perform matrix blending
        hierarchy = RPSKINATOMICGETDATA(atomic).hierarchy

        if None != hierarchy:
            meshHeader: "RpMeshHeader" = None
            resEntry: "RwResEntry" = None
            resEntryHeader: "RxD3D8ResEntryHeader" = None
            instancedData: "RxD3D8InstanceData" = None
            originalVertices: "RwV3d" = None
            originalNormals: "RwV3d" = None
            fillStaticInfo: "RwBool" = None
            vertexData: "RwUInt8" = None
            stride: "RwUInt32" = None
            vertexBuffer: "LPDIRECT3DVERTEXBUFFER8" = None

            # Get mesh info
            meshHeader = geometry.mesh

            # Get instanced data
            if geometry.numMorphTargets != 1:
                resEntry = atomic.repEntry
            else:
                resEntry = geometry.repEntry

            resEntryHeader = (resEntry + 1)
            instancedData = (resEntryHeader + 1)

            # Get original vertex information
            originalVertices = (const RwV3d *)
            (geometry.morphTarget.verts)

            if rpGEOMETRYNORMALS & RpGeometryGetFlags(geometry):
                originalNormals = (const RwV3d *)
                (geometry.morphTarget.normals)
            else:
                originalNormals = None

            # Check right vertexbuffer
            fillStaticInfo = ( (rpGEOMETRYPRELIT & RpGeometryGetFlags(geometry)) != 0 or RpGeometryGetNumTexCoordSets(geometry) > 0)

            vertexData = None

            stride = instancedData.stride

            if _rwD3D8SkinNeedsAManagedVertexBuffer(atomic, resEntryHeader):
                if not instancedData.managed:
                    _rxD3D8SkinAtomicCreateVertexBuffer(atomic, resEntryHeader, True)
                else:
                    fillStaticInfo = False

                vertexBuffer = instancedData.vertexBuffer

                IDirect3DVertexBuffer8_Lock( vertexBuffer, (instancedData.baseIndex - instancedData.minVert) * stride, geometry.numVertices * stride, vertexData, D3DLOCK_NOSYSLOCK)
            else:
                baseIndex: "RwUInt32" = None
                numMeshes: "RwUInt32" = None

                if instancedData.managed:
                    _rxD3D8VertexBufferManagerDestroy(instancedData.vertexShader, stride * geometry.numVertices, instancedData.vertexBuffer, (instancedData.baseIndex - instancedData.minVert))

                RwD3D8DynamicVertexBufferLock(stride, geometry.numVertices, (void **)&vertexBuffer, (void **)&vertexData, baseIndex)
                # Fix the base index
                numMeshes = resEntryHeader.numMeshes

                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    instancedData.managed = False
                    instancedData.vertexBuffer = vertexBuffer
                    instancedData.baseIndex = baseIndex + instancedData.minVert

                    instancedData += 1
                while numMeshes -= 1:
                    pass  # TODO(snake): port the rest of this

                if vertexData != None:
                    vertices: "RwUInt8" = None
                    normals: "RwUInt8" = None

                    # Find Destination offset
                    vertices = vertexData

                    if originalNormals != None:
                        normals = vertexData + len(RwV3d)
                    else:
                        normals = None

                    # #if !defined(NOASM) && !defined(NOSSEASM)
                    if _rwIntelSSEsupported():
                        matrixArray: "RwMatrix" = None

                        matrixArray = _rwD3D8SkinPrepareMatrix(atomic, skin, hierarchy)

                        if skin.vertexMaps.maxWeights > 2:
                            _rpSkinIntelSSEMatrixBlend(geometry.numVertices, skin.vertexMaps.matrixWeights, skin.vertexMaps.matrixIndices, matrixArray, vertices, originalVertices, normals, originalNormals, stride)
                        elif skin.vertexMaps.maxWeights > 1:
                            _rpSkinIntelSSEMatrixBlend2Weights(geometry.numVertices, skin.vertexMaps.matrixWeights, skin.vertexMaps.matrixIndices, matrixArray, vertices, originalVertices, normals, originalNormals, stride)
                        else:
                            if skin.boneData.numUsedBones == 1:
                                _rpSkinIntelSSEMatrixBlend1Matrix( geometry.numVertices, &(matrixArray[skin.boneData.usedBoneList[0]]), vertices, originalVertices, normals, originalNormals, stride)
                            else:
                                _rpSkinIntelSSEMatrixBlend1Weight( geometry.numVertices, skin.vertexMaps.matrixIndices, matrixArray, vertices, originalVertices, normals, originalNormals, stride)
                    else:
                        pass  # TODO(snake): port the rest of this
                        # #endif
                    if True:  # scoped block (python does not have those, so here is an if)
                        matrixArray: "_rwD3D8MatrixTransposed" = None

                        matrixArray = _rwD3D8SkinPrepareMatrixTransposed(atomic, skin, hierarchy)

                        # Vertex blending
                        if skin.vertexMaps.maxWeights > 2:
                            D3D8SkinGenericMatrixBlend(geometry.numVertices, skin.vertexMaps.matrixWeights, skin.vertexMaps.matrixIndices, matrixArray, vertices, originalVertices, normals, originalNormals, stride)
                        elif skin.vertexMaps.maxWeights > 1:
                            D3D8SkinGenericMatrixBlend2Weights(geometry.numVertices, skin.vertexMaps.matrixWeights, skin.vertexMaps.matrixIndices, matrixArray, vertices, originalVertices, normals, originalNormals, stride)
                        else:
                            if skin.boneData.numUsedBones == 1:
                                D3D8SkinGenericMatrixBlend1Matrix( geometry.numVertices, &(matrixArray[skin.boneData.usedBoneList[0]]), vertices, originalVertices, normals, originalNormals, stride)
                            else:
                                D3D8SkinGenericMatrixBlend1Weight( geometry.numVertices, skin.vertexMaps.matrixIndices, matrixArray, vertices, originalVertices, normals, originalNormals, stride)

                    # Fill texture coords and prelit
                    if fillStaticInfo:
                        _rxD3D8SkinGeometryInstanceStaticInfo(geometry, resEntryHeader, vertexData)

                    IDirect3DVertexBuffer8_Unlock(vertexBuffer)

            atomic.interpolator.flags &= ~rpINTERPOLATORDIRTYINSTANCE

    RWRETURNVOID()

#
# _rxD3D8SkinInstance
#
# Purpose:   To instance.
#
# On entry:
#
# On exit :
static RwResEntry *
_rxD3D8SkinInstance(const RpAtomic *atomic, void *owner, RwResEntry **resEntryPointer, RpMeshHeader *meshHeader, _rxD3D8SkinInstanceNodeData *privateData __RWUNUSED__, RwUInt32 flags __RWUNUSED__, RwBool reinstance __RWUNUSED__)
    resEntryHeader: "RxD3D8ResEntryHeader" = None
    instancedData: "RxD3D8InstanceData" = None
    resEntry: "RwResEntry" = None
    mesh: "RpMesh" = None
    numMeshes: "RwInt16" = None
    size: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rxD3D8SkinInstance"))

    #
    # Calculate the amount of memory to allocate

    # RxD3D8ResEntryHeader, stores serialNumber & numMeshes
    size = len(RxD3D8ResEntryHeader)

    # RxD3D8InstanceData structures, one for each mesh
    size += len(RxD3D8InstanceData) * meshHeader.numMeshes

    #
    # Allocate the resource entry
    resEntry = RwResourcesAllocateResEntry(owner, resEntryPointer, size, D3D8SkinDestroyVertexBuffer)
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

        # Initialize vertex buffer managed to FALSE
        instancedData.baseIndex = 0

        instancedData.managed = False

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
    _rxD3D8SkinAtomicInstance(atomic, resEntryHeader, (RPSKINATOMICGETCONSTDATA(atomic).hierarchy != None))

    RWRETURN(resEntry)

#
# _rwSkinD3D8AtomicAllInOneNode
RwBool
_rwSkinD3D8AtomicAllInOneNode(RxPipelineNodeInstance *self, const RxPipelineNodeParam *params)
    privateData: "_rxD3D8SkinInstanceNodeData" = None
    atomic: "RpAtomic" = None
    geometry: "RpGeometry" = None
    resEntry: "RwResEntry" = None
    meshHeader: "RpMeshHeader" = None
    geomFlags: "RwUInt32" = None
    matrix: "RwMatrix" = None
    lighting: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rwSkinD3D8AtomicAllInOneNode"))
    RWASSERT(None != self)
    RWASSERT(None != params)

    privateData = self.privateData

    atomic = RxPipelineNodeParamGetData(params)
    RWASSERT(None != atomic)

    geometry = RpAtomicGetGeometry(atomic)
    RWASSERT(None != geometry)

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

    # If the geometry has more than one morph target the resEntry in the
    # atomic is used else the resEntry in the geometry
    if geometry.numMorphTargets != 1:
        resEntry = atomic.repEntry
    else:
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

        if geometry.numMorphTargets != 1:
            owner = atomic
            resEntryPointer = atomic.repEntry
        else:
            owner = geometry
            resEntryPointer = geometry.repEntry

        #
        # Create vertex buffers and instance
        resEntry = _rxD3D8SkinInstance(atomic, owner, resEntryPointer, meshHeader, privateData, geomFlags, False)
        if not resEntry:
            RWRETURN(False)

        # The geometry is up to date
        geometry.lockedSinceLastInst = 0
    else:
        # We have a resEntry so use it
        RwResourcesUseResEntry(resEntry)

    # Update skin vertices
    SkinMatBlendAtomicRender(atomic)

    #
    # Set up lights
    if privateData.lightingCallback:
        privateData.lightingCallback(atomic)

    #
    # Set the world transform to identity because all the akin matrix were in world space
    matrix = RwFrameGetLTM(RpAtomicGetFrame(atomic))

    RwD3D8SetTransformWorld(matrix)

    # Check if we need to normalize
    RwD3D8GetRenderState(D3DRS_LIGHTING, lighting)

    if lighting:
        if _rpSkinGlobals.platform.hardwareTL:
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
    if privateData.renderCallback:
        privateData.renderCallback(resEntry, atomic, rpATOMIC, geomFlags)

    # #ifdef RWMETRICS
    # Now update our metrics statistics
    RWSRCGLOBAL(metrics).numVertices += RpGeometryGetNumVertices(geometry)
    RWSRCGLOBAL(metrics).numTriangles += RpGeometryGetNumTriangles(geometry)
    # #endif

    RWRETURN(True)

#
# _rwD3D8SkinPrepareMatrix
# Inputs :
# Outputs:   return the aligned matrix cache
RwMatrix *
_rwD3D8SkinPrepareMatrix(RpAtomic *atomic, RpSkin *skin, RpHAnimHierarchy *hierarchy)
    RWFUNCTION(RWSTRING("_rwD3D8SkinPrepareMatrix"))

    if _rpSkinGlobals.platform.lastHierarchyUsed != hierarchy or _rpSkinGlobals.platform.lastRenderFrame != RWSRCGLOBAL(renderFrame) or _rpSkinGlobals.platform.lastFrame != RpAtomicGetFrame(atomic):
        i: "RwInt32" = None
        matrix: "RwMatrix" = None

        _rpSkinPrepareAtomicMatrix(atomic, skin, hierarchy)

        matrix = _rpSkinGlobals.matrixCache.aligned
        for i in range(0, hierarchy.numNodes):
            matrix.flags=0
            matrix.pad1=0
            matrix.pad2=0
            matrix.pad3=0
            matrix += 1

        _rpSkinGlobals.platform.lastHierarchyUsed = hierarchy
        _rpSkinGlobals.platform.lastRenderFrame = RWSRCGLOBAL(renderFrame)
        _rpSkinGlobals.platform.lastFrame = RpAtomicGetFrame(atomic)

    RWRETURN(_rpSkinGlobals.matrixCache.aligned)

#
# _rwD3D8SkinPrepareMatrixTransposed
# Inputs :
# Outputs:   return the aligned matrix cache
_rwD3D8MatrixTransposed *
_rwD3D8SkinPrepareMatrixTransposed(RpAtomic *atomic, RpSkin *skin, RpHAnimHierarchy *hierarchy)
    RWFUNCTION(RWSTRING("_rwD3D8SkinPrepareMatrixTransposed"))

    if _rpSkinGlobals.platform.lastHierarchyUsed != hierarchy or _rpSkinGlobals.platform.lastRenderFrame != RWSRCGLOBAL(renderFrame) or _rpSkinGlobals.platform.lastFrame != RpAtomicGetFrame(atomic):
        D3D8SkinPrepareAtomicMatrixTransposed(atomic, skin, hierarchy)

        _rpSkinGlobals.platform.lastHierarchyUsed = hierarchy
        _rpSkinGlobals.platform.lastRenderFrame = RWSRCGLOBAL(renderFrame)
        _rpSkinGlobals.platform.lastFrame = RpAtomicGetFrame(atomic)

    RWRETURN(_rpSkinGlobals.matrixCache.aligned)

# ===========================================================================
# --- Private functions -----------------------------------------------------*
# ===========================================================================

#
# _rpSkinPipelinesDestroy
# Destroy the skinning pipelines.
# Inputs :   None
# Outputs:   RwBool - on success.
RwBool
_rpSkinPipelinesDestroy(void)
    pipeIndex: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpSkinPipelinesDestroy"))
    #
    # if (_rpSkinPipeline(rpSKIND3D8PIPELINEGENERIC))
    # {
    # RxPipelineDestroy(_rpSkinPipeline(rpSKIND3D8PIPELINEGENERIC));
    #
    # _rpSkinPipeline(rpSKIND3D8PIPELINEGENERIC) = NULL;
    # }
    #
    # if (_rpSkinPipeline(rpSKIND3D8PIPELINEMATFX))
    # {
    # RxPipelineDestroy(_rpSkinPipeline(rpSKIND3D8PIPELINEMATFX));
    #
    # _rpSkinPipeline(rpSKIND3D8PIPELINEMATFX) = NULL;
    # }
    #
    # if (_rpSkinPipeline(rpSKIND3D8PIPELINETOON))
    # {
    # RxPipelineDestroy(_rpSkinPipeline(rpSKIND3D8PIPELINETOON));
    #
    # _rpSkinPipeline(rpSKIND3D8PIPELINETOON) = NULL;
    # }
    for pipeIndex in range(rpSKIND3D8PIPELINEGENERIC, rpSKIND3D8PIPELINEMAX):
        if _rpSkinPipeline(pipeIndex):
            RxPipelineDestroy(_rpSkinPipeline(pipeIndex))

            _rpSkinPipeline(pipeIndex) = None

    RWRETURN(True)

#
# BonesUsedSort
int
def BonesUsedSort(data0, data1):
    index0 = data0
    index1 = data1

    RWFUNCTION(RWSTRING("BonesUsedSort"))

    RWRETURN(*index0 - *index1)

#
# _rpSkinInitialize
#
# Initialise an atomic's matrix-blending skin data.
#
# Inputs :   RpGeometry * - Pointer to a skinned geometry.
# Outputs:   RpGeometry * - Pointer to the skinned geometry on success.
RpGeometry *
_rpSkinInitialize(RpGeometry *geometry)
    skin: "RpSkin" = None

    RWFUNCTION(RWSTRING("_rpSkinInitialize"))
    RWASSERT(None != geometry)

    skin = *RPSKINGEOMETRYGETDATA(geometry)

    if skin != None:
        n: "RwInt32" = None
        matrixWeights: "RwMatrixWeights" = None
        matrixIndexMap: "RwUInt32" = None

        matrixWeights = skin.vertexMaps.matrixWeights

        matrixIndexMap = skin.vertexMaps.matrixIndices

        for n in range(0, geometry.numVertices):
            RWASSERT(FLOATASINT(matrixWeights.w0) > FLOATASINT(Zero))

            if FLOATASINT(matrixWeights.w0) < FLOATASINT(One):
                bCheck: "RwBool" = None

                # Sort indices and weights
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    bCheck = False

                    if FLOATASINT(matrixWeights.w0) < FLOATASINT(matrixWeights.w1):
                        indices = (matrixIndexMap + n)

                        temp = indices[0]
                        tempf = matrixWeights.w0

                        indices[0] = indices[1]
                        indices[1] = temp

                        matrixWeights.w0 = matrixWeights.w1
                        matrixWeights.w1 = tempf

                        bCheck = True

                    if FLOATASINT(matrixWeights.w1) < FLOATASINT(matrixWeights.w2):
                        indices = (matrixIndexMap + n)

                        temp = indices[1]
                        tempf = matrixWeights.w1

                        indices[1] = indices[2]
                        indices[2] = temp

                        matrixWeights.w1 = matrixWeights.w2
                        matrixWeights.w2 = tempf

                        bCheck = True

                    if FLOATASINT(matrixWeights.w2) < FLOATASINT(matrixWeights.w3):
                        indices = (matrixIndexMap + n)

                        temp = indices[2]
                        tempf = matrixWeights.w2

                        indices[2] = indices[3]
                        indices[3] = temp

                        matrixWeights.w2 = matrixWeights.w3
                        matrixWeights.w3 = tempf

                        bCheck = True
                while bCheck:
                    pass  # TODO(snake): port the rest of this

                matrixWeights += 1

    # Sort the used bones list
    if skin.boneData.usedBoneList != None:
        qsort(skin.boneData.usedBoneList, skin.boneData.numUsedBones, len(RwUInt8), BonesUsedSort)

    RWRETURN(geometry)


#
# _rpSkinDeinitialize
# Platform specific deinitialize function for skinned geometry's.
# Inputs :  *geometry    - Pointer to the skinned geometry.
# Outputs:  RpGeometry * - The geometry which has been deinitialized.
RpGeometry *
_rpSkinDeinitialize(RpGeometry *geometry)
    skin: "RpSkin" = None

    RWFUNCTION(RWSTRING("_rpSkinDeinitialize"))
    RWASSERT(None != geometry)

    skin = *RPSKINGEOMETRYGETDATA(geometry)

    if None != skin:
        pass  # TODO(snake): port the rest of this

    RWRETURN(geometry)

# ===========================================================================
# --- Plugin Native Serialization Functions ---------------------------------*
# ===========================================================================

#
# _rpSkinGeometryNativeSize
RwInt32
_rpSkinGeometryNativeSize(const RpGeometry *geometry __RWUNUSED__)
    # #if 0
    size: "RwInt32" = None
    skin: "RpSkin" = None
    # #endif /* 0 */

    RWFUNCTION(RWSTRING("_rpSkinGeometryNativeSize"))

    # #if 0
    RWASSERT(geometry)

    # Chunk header for version number + platform specific ID
    size = rwCHUNKHEADERSIZE + len(RwPlatformID)

    # Num bones.
    size += len(RwUInt32)

    # ...

    RWRETURN(size)
    # #endif /* 0 */

    RWRETURN(0)

#
# _rpSkinGeometryNativeWrite
RwStream *
_rpSkinGeometryNativeWrite(RwStream *stream, const RpGeometry *geometry)
    id = rwID_PCD3D8
    size: "RwInt32" = None
    skin: "RpSkin" = None

    RWFUNCTION(RWSTRING("_rpSkinGeometryNativeWrite"))
    RWASSERT(stream)
    RWASSERT(geometry)

    # Get size of data to write
    size = _rpSkinGeometryNativeSize(geometry) - rwCHUNKHEADERSIZE

    # Write a chunk header so we get a VERSION NUMBER
    if not RwStreamWriteChunkHeader(stream, rwID_STRUCT, size):
        RWRETURN(None)

    # Write a platform unique identifier
    if not RwStreamWriteInt32(stream, (RwInt32 *)&id, len(RwPlatformID)):
        RWRETURN(None)

    skin = *RPSKINGEOMETRYGETCONSTDATA(geometry)

    #
    # Write the number of bones
    if not RwStreamWriteInt32(stream, (const RwInt32 *)&(skin.boneData.numBones), len(RwUInt32)):
        RWRETURN(None)

    RWRETURN(stream)

#
# _rpSkinGeometryNativeRead
RwStream *
_rpSkinGeometryNativeRead(RwStream *stream, RpGeometry *geometry)
    RwUInt32 version, size
    id: "RwPlatformID" = None
    skin: "RpSkin" = None

    RWFUNCTION(RWSTRING("_rpSkinGeometryNativeRead"))
    RWASSERT(stream)
    RWASSERT(geometry)

    if not RwStreamFindChunk(stream, rwID_STRUCT, (RwUInt32 *)&size, version):
        RWRETURN(None)

    if (version < rwLIBRARYBASEVERSION) or (version > rwLIBRARYCURRENTVERSION):
        RWERROR((E_RW_BADVERSION))
        RWRETURN(None)

    # Read the platform unique identifier
    if not RwStreamReadInt32(stream, (RwInt32 *)&id, len(RwPlatformID)):
        RWRETURN(None)

    # Check this data is funky for this platform
    if rwID_PCD3D8 != id:
        RWASSERT(rwID_PCD3D8 == id)

        RWRETURN(None)

    # Create a new skin
    skin = RwFreeListAlloc(_rpSkinGlobals.freeList, rwID_SKINPLUGIN | rwMEMHINTDUR_EVENT)
    RWASSERT(None != skin)

    # Clean the skin.
    memset(skin, 0, len(RpSkin))

    # Read the number of bones
    if not RwStreamReadInt32(stream, (RwInt32 *)&skin.boneData.numBones, len(RwInt32)):
        RWRETURN(None)

    RpSkinGeometrySetSkin(geometry, skin)

    RWRETURN(stream)

# ===========================================================================
# --- Plugin Engine Functions -----------------------------------------------*
# ===========================================================================

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================
