# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskinmatfx/win/ssematbl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskinmatfx/win/ssematbl.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  :   ssematbl.h                                                  *
# *
# Purpose :   Intel sse matrix-blending functions                         *
# *

# #ifndef SSEMATBL_H  (preprocessor? i barely know her)
SSEMATBL_H = True

#
# Includes

#
# Defines

#
# Global Types


#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern void _rpSkinIntelSSEMatrixBlend( RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const RwMatrix *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)

    extern void _rpSkinIntelSSEMatrixBlend2Weights( RwInt32 numVertices, const RwMatrixWeights *matrixWeightsMap, const RwUInt32 *matrixIndexMap, const RwMatrix *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)

    extern void _rpSkinIntelSSEMatrixBlend1Matrix(RwInt32 numVertices, const RwMatrix *matrix, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)

    extern void _rpSkinIntelSSEMatrixBlend1Weight(RwInt32 numVertices, const RwUInt32 *matrixIndexMap, const RwMatrix *matrixArray, RwUInt8 *vertices, const RwV3d *originalVertices, RwUInt8 *normals, const RwV3d *originalNormals, RwUInt32 stride)
    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* SSEMATBL_H */
