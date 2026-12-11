# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskintoon/d3d9/skind3d9generic.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskintoon/d3d9/skind3d9generic.c` (1024 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
import d3d9  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rpskin import *  # noqa: F403 (it is fine)

from skin import *  # noqa: F403 (it is fine)

from x86matbl import *  # noqa: F403 (it is fine)

from skind3d9generic import *  # noqa: F403 (it is fine)

# x64 (and x86 built for SSE) blend the bone matrices with SSE; the C
# versions below stay for any other build.
# #if defined(_M_X64) || (defined(_M_IX86_FP) && (_M_IX86_FP >= 1))  (preprocessor? i barely know her)
SKIN_GENERIC_SSE = True
import xmmintrin  # surely this is on PyPI
# #endif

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
# --- Local Global Variables ------------------------------------------------*
# ===========================================================================

One = 1.

# ===========================================================================
# --- Functions -------------------------------------------------------*
# ===========================================================================

# #if defined(SKIN_GENERIC_SSE)

# Each transposed matrix is three rows (x, y, z) of (right, up, at, pos).
# The weighted rows are summed first and the vertex is transformed once:
# sum(w * (M . v)) == (sum(w * M)) . v

SKINROW = lambda m, n: _mm_loadu_ps(((m)) + ((n) * 4))

__m128: "__forceinline" = None
def SkinSSETransform(r0, r1, r2, v):
    t0 = _mm_mul_ps(r0, v)
    t1 = _mm_mul_ps(r1, v)
    t2 = _mm_mul_ps(r2, v)
    t3 = _mm_setzero_ps()

    # (r0.v, r1.v, r2.v, 0)
    _MM_TRANSPOSE4_PS(t0, t1, t2, t3)

    return _mm_add_ps(_mm_add_ps(t0, t1), _mm_add_ps(t2, t3))

void: "__forceinline" = None
def SkinSSEStore(dst, v):
    _mm_storel_pi(dst, v)
    _mm_store_ss((dst + 8), _mm_movehl_ps(v, v))

void: "__forceinline" = None
def SkinSSEWriteVertex(vertex, normal, originalVertex, originalNormal, r0, r1, r2):
    SkinSSEStore(vertex, SkinSSETransform(r0, r1, r2, _mm_setr_ps(originalVertex.x, originalVertex.y, originalVertex.z, 1.0)))

    if None != normal:
        SkinSSEStore(normal, SkinSSETransform(r0, r1, r2, _mm_setr_ps(originalNormal.x, originalNormal.y, originalNormal.z, 0.0)))

SKINADDWEIGHTED = lambda r0, r1, r2, m, w: None
MACRO_START \
{ \
wv = _mm_set1_ps(w); \
r0 = _mm_add_ps(r0, _mm_mul_ps(SKINROW(m, 0), wv)); \
r1 = _mm_add_ps(r1, _mm_mul_ps(SKINROW(m, 1), wv)); \
r2 = _mm_add_ps(r2, _mm_mul_ps(SKINROW(m, 2), wv)); \
\
MACRO_STOP

void
_rpD3D9SkinGenericMatrixBlend(RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const _rwD3D9MatrixTransposed *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpD3D9SkinGenericMatrixBlend"))

    for i in range(0, numVertices):
        matrixWeights = &(matrixWeightsMap[i])
        matrixIndices = matrixIndexMap[i]
        matrix = &matrixArray[matrixIndices & 0xFF]
        __m128 r0, r1, r2

        if FLOATASINT(matrixWeights.w0) >= FLOATASINT(One):
            r0 = SKINROW(matrix, 0)
            r1 = SKINROW(matrix, 1)
            r2 = SKINROW(matrix, 2)
        else:
            w0 = _mm_set1_ps(matrixWeights.w0)

            r0 = _mm_mul_ps(SKINROW(matrix, 0), w0)
            r1 = _mm_mul_ps(SKINROW(matrix, 1), w0)
            r2 = _mm_mul_ps(SKINROW(matrix, 2), w0)

            matrix = matrixArray[(matrixIndices >> 8) & 0xFF]
            SKINADDWEIGHTED(r0, r1, r2, matrix, matrixWeights.w1)

            if FLOATASINT(matrixWeights.w2) > 0:
                matrix = matrixArray[(matrixIndices >> 16) & 0xFF]
                SKINADDWEIGHTED(r0, r1, r2, matrix, matrixWeights.w2)

                if FLOATASINT(matrixWeights.w3) > 0:
                    matrix = matrixArray[(matrixIndices >> 24) & 0xFF]
                    SKINADDWEIGHTED(r0, r1, r2, matrix, matrixWeights.w3)

        SkinSSEWriteVertex(vertices, normals, originalVertices, originalNormals, r0, r1, r2)

        vertices += stride
        originalVertices += 1

        if None != normals:
            normals += stride
            originalNormals += 1

    RWRETURNVOID()

void
_rpD3D9SkinGenericMatrixBlend1Weight(RwInt32 numVertices, const RwUInt32 *matrixIndexMap, const _rwD3D9MatrixTransposed *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpD3D9SkinGenericMatrixBlend1Weight"))

    for i in range(0, numVertices):
        matrix = &matrixArray[matrixIndexMap[i] & 0xFF]

        SkinSSEWriteVertex(vertices, normals, originalVertices, originalNormals, SKINROW(matrix, 0), SKINROW(matrix, 1), SKINROW(matrix, 2))

        vertices += stride
        originalVertices += 1

        if None != normals:
            normals += stride
            originalNormals += 1

    RWRETURNVOID()

void
_rpD3D9SkinGenericMatrixBlend1Matrix(RwInt32 numVertices, const _rwD3D9MatrixTransposed *matrix, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)
    r0 = SKINROW(matrix, 0)
    r1 = SKINROW(matrix, 1)
    r2 = SKINROW(matrix, 2)
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpD3D9SkinGenericMatrixBlend1Matrix"))

    for i in range(0, numVertices):
        SkinSSEWriteVertex(vertices, normals, originalVertices, originalNormals, r0, r1, r2)

        vertices += stride
        originalVertices += 1

        if None != normals:
            normals += stride
            originalNormals += 1

    RWRETURNVOID()

void
_rpD3D9SkinGenericMatrixBlend2Weights(RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const _rwD3D9MatrixTransposed *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpD3D9SkinGenericMatrixBlend2Weights"))

    for i in range(0, numVertices):
        matrixWeights = &(matrixWeightsMap[i])
        matrixIndices = matrixIndexMap[i]
        matrix1 = &matrixArray[matrixIndices & 0xFF]
        __m128 r0, r1, r2

        if FLOATASINT(matrixWeights.w0) >= FLOATASINT(One):
            r0 = SKINROW(matrix1, 0)
            r1 = SKINROW(matrix1, 1)
            r2 = SKINROW(matrix1, 2)
        else:
            matrix2 = &matrixArray[(matrixIndices >> 8) & 0xFF]
            w0 = _mm_set1_ps(matrixWeights.w0)

            r0 = _mm_mul_ps(SKINROW(matrix1, 0), w0)
            r1 = _mm_mul_ps(SKINROW(matrix1, 1), w0)
            r2 = _mm_mul_ps(SKINROW(matrix1, 2), w0)

            SKINADDWEIGHTED(r0, r1, r2, matrix2, matrixWeights.w1)

        SkinSSEWriteVertex(vertices, normals, originalVertices, originalNormals, r0, r1, r2)

        vertices += stride
        originalVertices += 1

        if None != normals:
            normals += stride
            originalNormals += 1

    RWRETURNVOID()

# #else /* defined(SKIN_GENERIC_SSE) */

#
# _rpD3D9SkinGenericMatrixBlend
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
void
_rpD3D9SkinGenericMatrixBlend(RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const _rwD3D9MatrixTransposed *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)
    RwV3d vertex, normal
    i = 0

    RWFUNCTION(RWSTRING("_rpD3D9SkinGenericMatrixBlend"))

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
# _rpD3D9SkinGenericMatrixBlend1Weight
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
void
_rpD3D9SkinGenericMatrixBlend1Weight(RwInt32 numVertices, const RwUInt32 *matrixIndexMap, const _rwD3D9MatrixTransposed *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)
    RWFUNCTION(RWSTRING("_rpD3D9SkinGenericMatrixBlend1Weight"))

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
# _rpD3D9SkinGenericMatrixBlend1Matrix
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
void
_rpD3D9SkinGenericMatrixBlend1Matrix(RwInt32 numVertices, const _rwD3D9MatrixTransposed *matrix, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)
    RWFUNCTION(RWSTRING("_rpD3D9SkinGenericMatrixBlend1Matrix"))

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
# _rpD3D9SkinGenericMatrixBlend2Weights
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
void
_rpD3D9SkinGenericMatrixBlend2Weights(RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const _rwD3D9MatrixTransposed *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)
    RwV3d vertex, normal
    i = 0

    RWFUNCTION(RWSTRING("_rpD3D9SkinGenericMatrixBlend2Weights"))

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

# #endif /* defined(SKIN_GENERIC_SSE) */

#
# _rwD3D9MatrixMultiplyTranspose
#
# On entry   : Dest matrix pointer, two source matrix pointers
# On exit    : Matrix pointer contains transposed result
void
_rwD3D9MatrixMultiplyTranspose(_rwD3D9MatrixTransposed *dstMat, const RwMatrix *matA, const RwMatrix *matB)
    RWFUNCTION(RWSTRING("_rwD3D9MatrixMultiplyTranspose"))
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
# _rwD3D9MatrixCopyTranspose
void
_rwD3D9MatrixCopyTranspose(_rwD3D9MatrixTransposed *dstMat, const RwMatrix *mat)
    RWFUNCTION(RWSTRING("_rwD3D9MatrixCopyTranspose"))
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
# D3D9SkinPrepareAtomicMatrixTransposed
#
# Purpose: Setup matrices for skinning.
#
# On entry: atomic    - Pointer to RpAtomic containing geometry data
# skin      - Pointer to RpSkin containing bones and weights data
# hierarchy - Pointer to RpHAnimHierarchy
# On exit : Pointer to RwMatrix, which is the base of the array of skinning matrices
# or NULL if there is no skinning data.
void: "static" = None
def D3D9SkinPrepareAtomicMatrixTransposed(atomic, skin, hierarchy):
    matrixArray = None

    RWFUNCTION(RWSTRING("D3D9SkinPrepareAtomicMatrixTransposed"))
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

                _rwD3D9MatrixMultiplyTranspose(matrixArray[i], temmatrix, inverseAtomicLTM )
        elif hierarchy.flags & rpHANIMHIERARCHYLOCALSPACEMATRICES:
            for i in range(0, hierarchy.numNodes):
                _rwD3D9MatrixMultiplyTranspose( matrixArray[i], skinToBone[i], &(hierarchy.pMatrixArray[i]) )
        else:
            RwMatrixInvert(inverseAtomicLTM, RwFrameGetLTM(RpAtomicGetFrame(atomic)))

            for i in range(0, hierarchy.numNodes):
                RwMatrixMultiply( temmatrix, skinToBone[i], &(hierarchy.pMatrixArray[i]) )

                _rwD3D9MatrixMultiplyTranspose(matrixArray[i], temmatrix, inverseAtomicLTM )

    RWRETURNVOID()

#
# _rwD3D9SkinPrepareMatrixTransposed
# Inputs :
# Outputs:   return the aligned matrix cache
_rwD3D9MatrixTransposed *
_rwD3D9SkinPrepareMatrixTransposed(RpAtomic *atomic, RpSkin *skin, RpHAnimHierarchy *hierarchy)
    RWFUNCTION(RWSTRING("_rwD3D9SkinPrepareMatrixTransposed"))

    if _rpSkinGlobals.platform.lastHierarchyUsed != hierarchy or _rpSkinGlobals.platform.lastRenderFrame != RWSRCGLOBAL(renderFrame) or _rpSkinGlobals.platform.lastFrame != RpAtomicGetFrame(atomic):
        D3D9SkinPrepareAtomicMatrixTransposed(atomic, skin, hierarchy)

        _rpSkinGlobals.platform.lastHierarchyUsed = hierarchy
        _rpSkinGlobals.platform.lastRenderFrame = RWSRCGLOBAL(renderFrame)
        _rpSkinGlobals.platform.lastFrame = RpAtomicGetFrame(atomic)

    RWRETURN(_rpSkinGlobals.matrixCache.aligned)

#
# _rwD3D9SkinPrepareMatrix
# Inputs :
# Outputs:   return the aligned matrix cache
RwMatrix *
_rwD3D9SkinPrepareMatrix(RpAtomic *atomic, RpSkin *skin, RpHAnimHierarchy *hierarchy)
    RWFUNCTION(RWSTRING("_rwD3D9SkinPrepareMatrix"))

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
