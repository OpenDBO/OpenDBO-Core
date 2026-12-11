# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfx/win/x64matbl.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfx/win/x64matbl.c` (291 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  :   x64matbl.c                                                  *
# *
# Purpose :   x64 C fallback for Intel SSE matrix-blending functions      *
# *

from rpplugin import *  # noqa: F403 (it is fine)
from rwcore import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from rpskin import *  # noqa: F403 (it is fine)
from skin import *  # noqa: F403 (it is fine)
from ssematbl import *  # noqa: F403 (it is fine)

FLOATASINT = lambda f: (*((const RwInt32 *)&(f)))

MATRIXPROCESSX = lambda m, o, w: None
( ( (m).right.x * (o).x + (m).up.x * (o).y + (m).at.x * (o).z + (m).pos.x ) * (w) )
MATRIXPROCESSY = lambda m, o, w: None
( ( (m).right.y * (o).x + (m).up.y * (o).y + (m).at.y * (o).z + (m).pos.y ) * (w) )
MATRIXPROCESSZ = lambda m, o, w: None
( ( (m).right.z * (o).x + (m).up.z * (o).y + (m).at.z * (o).z + (m).pos.z ) * (w) )

MATRIXNORMALPROCESSX = lambda m, o, w: None
( ( (m).right.x * (o).x + (m).up.x * (o).y + (m).at.x * (o).z ) * (w) )
MATRIXNORMALPROCESSY = lambda m, o, w: None
( ( (m).right.y * (o).x + (m).up.y * (o).y + (m).at.y * (o).z ) * (w) )
MATRIXNORMALPROCESSZ = lambda m, o, w: None
( ( (m).right.z * (o).x + (m).up.z * (o).y + (m).at.z * (o).z ) * (w) )

#
# _rpSkinIntelSSEMatrixBlend1Matrix
#
# x64 C fallback: transform vertices/normals by a single matrix.
void
_rpSkinIntelSSEMatrixBlend1Matrix(RwInt32 numVertices, const RwMatrix *matrix, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpSkinIntelSSEMatrixBlend1Matrix"))

    for i in range(0, numVertices):
        vert = vertices
        vert.x = MATRIXPROCESSX(matrix, originalVertices[i], 1.0)
        vert.y = MATRIXPROCESSY(matrix, originalVertices[i], 1.0)
        vert.z = MATRIXPROCESSZ(matrix, originalVertices[i], 1.0)
        vertices += stride

        if normals != None:
            norm = normals
            norm.x = MATRIXNORMALPROCESSX(matrix, originalNormals[i], 1.0)
            norm.y = MATRIXNORMALPROCESSY(matrix, originalNormals[i], 1.0)
            norm.z = MATRIXNORMALPROCESSZ(matrix, originalNormals[i], 1.0)
            normals += stride

    RWRETURNVOID()

#
# _rpSkinIntelSSEMatrixBlend1Weight
#
# x64 C fallback: each vertex has exactly 1 matrix index (weight=1.0 implied).
void
_rpSkinIntelSSEMatrixBlend1Weight(RwInt32 numVertices, const RwUInt32 *matrixIndexMap, const RwMatrix *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpSkinIntelSSEMatrixBlend1Weight"))

    for i in range(0, numVertices):
        matrix = &matrixArray[matrixIndexMap[i] & 0xFF]
        vert = vertices
        vert.x = MATRIXPROCESSX(matrix, originalVertices[i], 1.0)
        vert.y = MATRIXPROCESSY(matrix, originalVertices[i], 1.0)
        vert.z = MATRIXPROCESSZ(matrix, originalVertices[i], 1.0)
        vertices += stride

        if normals != None:
            norm = normals
            norm.x = MATRIXNORMALPROCESSX(matrix, originalNormals[i], 1.0)
            norm.y = MATRIXNORMALPROCESSY(matrix, originalNormals[i], 1.0)
            norm.z = MATRIXNORMALPROCESSZ(matrix, originalNormals[i], 1.0)
            normals += stride

    RWRETURNVOID()

#
# _rpSkinIntelSSEMatrixBlend2Weights
#
# x64 C fallback: optimized path for 2-weight skinning.
void
_rpSkinIntelSSEMatrixBlend2Weights(RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const RwMatrix *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpSkinIntelSSEMatrixBlend2Weights"))

    for i in range(0, numVertices):
        matrixIndices = matrixIndexMap[i]
        weights = &matrixWeightsMap[i]
        matrix: "RwMatrix" = None
        vert = vertices
        vx = 0.0, vy = 0.0, vz = 0.0
        nx = 0.0, ny = 0.0, nz = 0.0

        if FLOATASINT(weights.w0) > 0:
            matrix = matrixArray[matrixIndices & 0xFF]
            vx += MATRIXPROCESSX(matrix, originalVertices[i], weights.w0)
            vy += MATRIXPROCESSY(matrix, originalVertices[i], weights.w0)
            vz += MATRIXPROCESSZ(matrix, originalVertices[i], weights.w0)

            if normals != None:
                nx += MATRIXNORMALPROCESSX(matrix, originalNormals[i], weights.w0)
                ny += MATRIXNORMALPROCESSY(matrix, originalNormals[i], weights.w0)
                nz += MATRIXNORMALPROCESSZ(matrix, originalNormals[i], weights.w0)

        if FLOATASINT(weights.w1) > 0:
            matrix = matrixArray[(matrixIndices >> 8) & 0xFF]
            vx += MATRIXPROCESSX(matrix, originalVertices[i], weights.w1)
            vy += MATRIXPROCESSY(matrix, originalVertices[i], weights.w1)
            vz += MATRIXPROCESSZ(matrix, originalVertices[i], weights.w1)

            if normals != None:
                nx += MATRIXNORMALPROCESSX(matrix, originalNormals[i], weights.w1)
                ny += MATRIXNORMALPROCESSY(matrix, originalNormals[i], weights.w1)
                nz += MATRIXNORMALPROCESSZ(matrix, originalNormals[i], weights.w1)

        vert.x = vx
        vert.y = vy
        vert.z = vz
        vertices += stride

        if normals != None:
            norm = normals
            norm.x = nx
            norm.y = ny
            norm.z = nz
            normals += stride

    RWRETURNVOID()

#
# _rpSkinIntelSSEMatrixBlend
#
# x64 C fallback: full 4-weight matrix blending.
void
_rpSkinIntelSSEMatrixBlend(RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const RwMatrix *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpSkinIntelSSEMatrixBlend"))

    for i in range(0, numVertices):
        matrixIndices = matrixIndexMap[i]
        weights = &matrixWeightsMap[i]
        matrix: "RwMatrix" = None
        vert = vertices
        vx = 0.0, vy = 0.0, vz = 0.0
        nx = 0.0, ny = 0.0, nz = 0.0

        if FLOATASINT(weights.w0) > 0:
            matrix = matrixArray[matrixIndices & 0xFF]
            vx += MATRIXPROCESSX(matrix, originalVertices[i], weights.w0)
            vy += MATRIXPROCESSY(matrix, originalVertices[i], weights.w0)
            vz += MATRIXPROCESSZ(matrix, originalVertices[i], weights.w0)
            if normals != None:
                nx += MATRIXNORMALPROCESSX(matrix, originalNormals[i], weights.w0)
                ny += MATRIXNORMALPROCESSY(matrix, originalNormals[i], weights.w0)
                nz += MATRIXNORMALPROCESSZ(matrix, originalNormals[i], weights.w0)

        if FLOATASINT(weights.w1) > 0:
            matrix = matrixArray[(matrixIndices >> 8) & 0xFF]
            vx += MATRIXPROCESSX(matrix, originalVertices[i], weights.w1)
            vy += MATRIXPROCESSY(matrix, originalVertices[i], weights.w1)
            vz += MATRIXPROCESSZ(matrix, originalVertices[i], weights.w1)
            if normals != None:
                nx += MATRIXNORMALPROCESSX(matrix, originalNormals[i], weights.w1)
                ny += MATRIXNORMALPROCESSY(matrix, originalNormals[i], weights.w1)
                nz += MATRIXNORMALPROCESSZ(matrix, originalNormals[i], weights.w1)

        if FLOATASINT(weights.w2) > 0:
            matrix = matrixArray[(matrixIndices >> 16) & 0xFF]
            vx += MATRIXPROCESSX(matrix, originalVertices[i], weights.w2)
            vy += MATRIXPROCESSY(matrix, originalVertices[i], weights.w2)
            vz += MATRIXPROCESSZ(matrix, originalVertices[i], weights.w2)
            if normals != None:
                nx += MATRIXNORMALPROCESSX(matrix, originalNormals[i], weights.w2)
                ny += MATRIXNORMALPROCESSY(matrix, originalNormals[i], weights.w2)
                nz += MATRIXNORMALPROCESSZ(matrix, originalNormals[i], weights.w2)

        if FLOATASINT(weights.w3) > 0:
            matrix = matrixArray[(matrixIndices >> 24) & 0xFF]
            vx += MATRIXPROCESSX(matrix, originalVertices[i], weights.w3)
            vy += MATRIXPROCESSY(matrix, originalVertices[i], weights.w3)
            vz += MATRIXPROCESSZ(matrix, originalVertices[i], weights.w3)
            if normals != None:
                nx += MATRIXNORMALPROCESSX(matrix, originalNormals[i], weights.w3)
                ny += MATRIXNORMALPROCESSY(matrix, originalNormals[i], weights.w3)
                nz += MATRIXNORMALPROCESSZ(matrix, originalNormals[i], weights.w3)

        vert.x = vx
        vert.y = vy
        vert.z = vz
        vertices += stride

        if normals != None:
            norm = normals
            norm.x = nx
            norm.y = ny
            norm.z = nz
            normals += stride

    RWRETURNVOID()
